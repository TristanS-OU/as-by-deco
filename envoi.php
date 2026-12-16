<?php
// Reçoit le formulaire de devis et l'envoie par e-mail. Nécessite un hébergement PHP (IONOS, OVH...).
const DESTINATAIRE = 'asbydeco@outlook.fr';
// À la mise en ligne : une adresse du domaine du site, ex. 'site@exemple.fr' (sinon risque de spam).
const EXPEDITEUR = '';

header('Content-Type: application/json; charset=utf-8');
function fin(int $code, bool $ok): void { http_response_code($code); echo json_encode(['ok' => $ok]); exit; }
function champ(string $n, int $max, bool $multi = false): string {
    $v = $_POST[$n] ?? '';
    if (!is_string($v)) return '';
    $v = trim($multi ? str_replace("\r", '', $v) : preg_replace('/[\r\n\t]+/', ' ', $v));
    return mb_substr($v, 0, $max);
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') fin(405, false);
if (champ('site', 10) !== '') fin(200, true); // robot

$nom = champ('nom', 100); $email = champ('email', 150); $tel = champ('tel', 30);
$commune = champ('commune', 100); $projet = champ('projet', 40); $message = champ('message', 4000, true);
if ($nom === '' || $commune === '' || $message === '' || !filter_var($email, FILTER_VALIDATE_EMAIL)) fin(422, false);
if (EXPEDITEUR === '') fin(500, false);

$corps = "Nom : $nom\nE-mail : $email\nTéléphone : $tel\nCommune : $commune\nProjet : $projet\n\n$message\n";
$entetes = ['From' => 'Site Anne-Sophie Oger <' . EXPEDITEUR . '>', 'Reply-To' => $email,
            'MIME-Version' => '1.0', 'Content-Type' => 'text/plain; charset=utf-8', 'Content-Transfer-Encoding' => '8bit'];
$sujet = '=?UTF-8?B?' . base64_encode('Demande de devis depuis le site') . '?=';
$ok = mail(DESTINATAIRE, $sujet, $corps, $entetes, '-f' . EXPEDITEUR);
fin($ok ? 200 : 500, $ok);
