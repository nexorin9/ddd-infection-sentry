import express, { Request, Response } from 'express';
import * as fs from 'fs';
import * as path from 'path';

// Simple file upload handler without multer (to avoid additional dependency)
export function setupUploadRoutes(app: express.Application) {
    app.post('/api/upload', (req: Request, res: Response) => {
        let data = '';

        req.on('data', (chunk: Buffer) => {
            data += chunk.toString();
        });

        req.on('end', () => {
            try {
                // Expect JSON with { csv_content: "...", filename: "xxx.csv" }
                const body = JSON.parse(data);

                if (!body.csv_content) {
                    res.status(400).json({ error: 'No csv_content provided' });
                    return;
                }

                const filename = body.filename || 'ddd_data.csv';
                const destPath = path.join(__dirname, '../../../data', filename);

                // Ensure data directory exists
                fs.mkdirSync(path.dirname(destPath), { recursive: true });

                fs.writeFileSync(destPath, body.csv_content, 'utf-8');

                res.json({ success: true, path: destPath, records: body.csv_content.split('\n').length - 1 });
            } catch (error: any) {
                res.status(500).json({ error: error.message });
            }
        });
    });

    // Also support multipart form with CSV file directly in body (simple parsing)
    app.post('/api/upload-csv', (req: Request, res: Response) => {
        let body = '';

        req.on('data', (chunk: Buffer) => {
            body += chunk.toString();
        });

        req.on('end', () => {
            try {
                // Simple: body contains CSV content directly
                const destPath = path.join(__dirname, '../../../data/ddd_data.csv');

                fs.mkdirSync(path.dirname(destPath), { recursive: true });
                fs.writeFileSync(destPath, body, 'utf-8');

                const lines = body.split('\n').filter((l: string) => l.trim());
                res.json({ success: true, path: destPath, records: lines.length - 1 });
            } catch (error: any) {
                res.status(500).json({ error: error.message });
            }
        });
    });
}