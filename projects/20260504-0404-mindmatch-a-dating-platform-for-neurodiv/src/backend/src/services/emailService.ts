import sgMail from '@sendgrid/mail';

sgMail.setApiKey(process.env.SENDGRID_API_KEY || '');

export interface EmailOptions {
  to: string;
  subject: string;
  template: string;
  data: Record<string, any>;
}

/**
 * Send email using SendGrid
 */
export async function sendEmail(options: EmailOptions): Promise<boolean> {
  try {
    const { to, subject, template, data } = options;

    // Generate HTML content based on template
    const htmlContent = generateEmailTemplate(template, data);

    const msg = {
      to,
      from: process.env.SENDGRID_FROM_EMAIL || 'noreply@mindmatch.com',
      subject,
      html: htmlContent,
    };

    await sgMail.send(msg);
    console.log(`Email sent to ${to}`);
    return true;
  } catch (error) {
    console.error('Email sending error:', error);
    return false;
  }
}

/**
 * Generate email template HTML
 */
function generateEmailTemplate(template: string, data: Record<string, any>): string {
  const baseStyle = `
    <style>
      body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
      .container { max-width: 600px; margin: 0 auto; padding: 20px; }
      .header { background-color: #667eea; color: white; padding: 20px; text-align: center; border-radius: 5px 5px 0 0; }
      .content { background-color: #f9f9f9; padding: 20px; border: 1px solid #ddd; }
      .footer { background-color: #f0f0f0; padding: 10px; text-align: center; font-size: 12px; color: #666; }
      .button { display: inline-block; padding: 10px 20px; background-color: #667eea; color: white; text-decoration: none; border-radius: 5px; margin: 10px 0; }
      .button:hover { background-color: #5568d3; }
    </style>
  `;

  switch (template) {
    case 'emailVerification':
      return `
        ${baseStyle}
        <div class="container">
          <div class="header">
            <h1>Welcome to MindMatch</h1>
          </div>
          <div class="content">
            <p>Hi ${data.email},</p>
            <p>Thank you for signing up! Please verify your email address to complete your registration.</p>
            <p>
              <a href="${data.verificationUrl}" class="button">Verify Email</a>
            </p>
            <p>Or copy and paste this link in your browser:</p>
            <p><code>${data.verificationUrl}</code></p>
            <p>This link will expire in 24 hours.</p>
            <p>If you didn't create this account, please ignore this email.</p>
          </div>
          <div class="footer">
            <p>&copy; 2024 MindMatch. All rights reserved.</p>
          </div>
        </div>
      `;

    case 'passwordReset':
      return `
        ${baseStyle}
        <div class="container">
          <div class="header">
            <h1>Password Reset Request</h1>
          </div>
          <div class="content">
            <p>Hi ${data.email},</p>
            <p>We received a request to reset your password. Click the button below to reset it.</p>
            <p>
              <a href="${data.resetUrl}" class="button">Reset Password</a>
            </p>
            <p>Or copy and paste this link in your browser:</p>
            <p><code>${data.resetUrl}</code></p>
            <p>This link will expire in 24 hours.</p>
            <p>If you didn't request a password reset, please ignore this email.</p>
          </div>
          <div class="footer">
            <p>&copy; 2024 MindMatch. All rights reserved.</p>
          </div>
        </div>
      `;

    case 'matchNotification':
      return `
        ${baseStyle}
        <div class="container">
          <div class="header">
            <h1>You Have a New Match!</h1>
          </div>
          <div class="content">
            <p>Hi ${data.userName},</p>
            <p>Great news! You matched with <strong>${data.matchName}</strong>.</p>
            <p>Head over to MindMatch to start a conversation!</p>
            <p>
              <a href="${process.env.FRONTEND_URL}/matches" class="button">View Match</a>
            </p>
          </div>
          <div class="footer">
            <p>&copy; 2024 MindMatch. All rights reserved.</p>
          </div>
        </div>
      `;

    case 'newMessage':
      return `
        ${baseStyle}
        <div class="container">
          <div class="header">
            <h1>New Message</h1>
          </div>
          <div class="content">
            <p>Hi ${data.recipientName},</p>
            <p><strong>${data.senderName}</strong> sent you a message:</p>
            <p><em>"${data.messagePreview}"</em></p>
            <p>
              <a href="${process.env.FRONTEND_URL}/messages/${data.conversationId}" class="button">Reply</a>
            </p>
          </div>
          <div class="footer">
            <p>&copy; 2024 MindMatch. All rights reserved.</p>
          </div>
        </div>
      `;

    default:
      return `
        ${baseStyle}
        <div class="container">
          <div class="header">
            <h1>MindMatch</h1>
          </div>
          <div class="content">
            <p>Hello,</p>
            <p>Thank you for using MindMatch.</p>
          </div>
          <div class="footer">
            <p>&copy; 2024 MindMatch. All rights reserved.</p>
          </div>
        </div>
      `;
  }
}
