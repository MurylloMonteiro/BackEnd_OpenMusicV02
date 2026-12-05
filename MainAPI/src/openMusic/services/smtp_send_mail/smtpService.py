import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

import random

load_dotenv()


class smtpService:

    def __init__(self):
        pass

    def generate_random_code(self):
        print(random.randint(10000, 99999))

    def send_mail(self, tomail, code):
        port = 587
        smtp_server = "smtp.gmail.com"

        texte = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>
<body style="margin:0;padding:0;font-family:'Segoe UI',Roboto,Arial,Helvetica,sans-serif;color:#20243a;">

  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Seu código de recuperação do OpenMusic: {code}</div>

  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background-color:#f4f5f7;padding:40px 14px;">
    <tr><td align="center">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:540px;background-color:#ffffff;border-radius:24px;overflow:hidden;">

        <tr>
          <td style="padding:36px 32px 32px;background-color:#FF590B;color:#ffffff;">
            <table role="presentation" cellpadding="0" cellspacing="0">
              <tr>
                <td style="width:42px;height:42px;background-color:rgba(255,255,255,0.22);border-radius:12px;text-align:center;font-size:22px;line-height:42px;">🎵</td>
                <td style="padding-left:12px;font-size:13px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;">OpenMusic</td>
              </tr>
            </table>
            <h1 style="font-size:28px;line-height:1.25;margin:26px 0 8px;font-weight:800;">Seu código de recuperação</h1>
            <p style="margin:0;font-size:15px;color:rgba(255,255,255,0.9);">Falta pouco para você voltar a ouvir sua música.</p>
          </td>
        </tr>

        <tr>
          <td style="padding:34px 32px 8px;font-size:16px;line-height:1.6;">
            <p style="margin:0 0 10px;font-size:19px;font-weight:bold;color:#20243a;">Olá! 👋</p>
            <p style="margin:0;color:#53586d;">Use o código abaixo para recuperar o acesso à sua conta:</p>
          </td>
        </tr>

        <tr>
          <td align="center" style="padding:22px 24px 26px;">
            <div style="display:inline-block;padding:20px 30px 20px 40px;border:2px dashed #FF8A3D;border-radius:18px;background-color:#FFF4EC;color:#E8480A;font-family:'Courier New',Courier,monospace;font-size:38px;font-weight:bold;letter-spacing:12px;">{code}</div>
          </td>
        </tr>

        <tr>
          <td style="padding:0 32px 26px;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background-color:#FFF8E6;border-left:4px solid #FFB020;border-radius:10px;">
              <tr>
                <td style="padding:14px 18px;font-size:14px;line-height:1.5;color:#7a4b00;">
                  ⏳ <strong>Este código é válido por 10 minutos.</strong><br>
                  Por segurança, não compartilhe com ninguém.
                </td>
              </tr>
            </table>
          </td>
        </tr>

        <tr>
          <td style="padding:0 32px;"><div style="height:1px;background-color:#ececf3;"></div></td>
        </tr>

        <tr>
          <td style="padding:22px 32px 32px;font-size:14px;line-height:1.6;color:#53586d;">
            <p style="margin:0;"><strong style="color:#20243a;">Não foi você?</strong><br>
            Ignore este e-mail. Sua senha continuará a mesma e nada será alterado.</p>
          </td>
        </tr>

        <tr>
          <td style="padding:20px 24px;background-color:#f7f7fb;text-align:center;color:#85899b;font-size:12px;line-height:1.6;">
            🎧 Mensagem automática do <strong style="color:#FF590B;">OpenMusic</strong>.<br>
            Não responda a este e-mail.
          </td>
        </tr>

      </table>
    </td></tr>
  </table>
</body>
</html>"""

        message = EmailMessage()
        message["Subject"] = "Código de recuperação do OpenMusic"
        message["FROM"] = os.environ.get("MAILADREES")
        message["TO"] = tomail

        message.add_alternative(texte, subtype="html")

        with smtplib.SMTP(smtp_server, port) as server:
            server.starttls()
            server.login(
                os.environ.get("MAILADREES"), os.environ.get("MAILAPPPASSWORD")
            )
            server.sendmail(os.environ.get("MAILADREES"), tomail, message.as_string())
