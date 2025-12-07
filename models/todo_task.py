from odoo import models, fields

class TodoTask(models.Model):
    _name = 'todo.task'  # اسم الجدول في قاعدة البيانات
    _description = 'task'  # وصف

    # الحقول المطلوبة:
    name = fields.Char("TodoTask")  
    description = fields.Text()
    due_date = fields.Date()
    assign_to_id = fields.Many2one('res.partner')
    state = fields.Selection([
            ('new', 'New'),
            ('in_progress', 'In Progress'),
            ('completed', 'Completed'),
        ])