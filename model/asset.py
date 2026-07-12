from odoo import models, fields, api


class AssetDepartment(models.Model):
    _name = "asset.department"
    _description = "Asset Department"

    name = fields.Char(string="Department Name", required=True)
    code = fields.Char(string="Department Code")
    active = fields.Boolean(default=True)


class AssetCategory(models.Model):
    _name = "asset.category"
    _description = "Asset Category"

    name = fields.Char(string="Category Name", required=True)
    description = fields.Text()
    active = fields.Boolean(default=True)
    
    
class Asset(models.Model):
    _name = "asset.asset"
    _description = "Asset"

    name = fields.Char(string="Asset Name", required=True)

    asset_tag = fields.Char(
        string="Asset Tag",
        required=True,
        copy=False,
        readonly=True,
        default="New"
    )

    serial_number = fields.Char(string="Serial Number")

    category_id = fields.Many2one(
        "asset.category",
        string="Category"
    )

    department_id = fields.Many2one(
        "asset.department",
        string="Department"
    )

    acquisition_date = fields.Date(string="Acquisition Date")

    acquisition_cost = fields.Float(string="Acquisition Cost")

    location = fields.Char(string="Location")

    condition = fields.Selection([
        ('new', 'New'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('damaged', 'Damaged')
    ], default='new')

    state = fields.Selection([
        ('available', 'Available'),
        ('allocated', 'Allocated'),
        ('reserved', 'Reserved'),
        ('maintenance', 'Under Maintenance'),
        ('lost', 'Lost'),
        ('retired', 'Retired'),
        ('disposed', 'Disposed')
    ], default='available')

    shared_bookable = fields.Boolean(string="Shared / Bookable")

    active = fields.Boolean(default=True)
    
@api.model
def create(self, vals):
    if vals.get('asset_tag', 'New') == 'New':
        last_asset = self.search([], order='id desc', limit=1)

        if last_asset:
            last_number = int(last_asset.asset_tag.split('-')[-1])
            vals['asset_tag'] = f"AF-{last_number + 1:04d}"
        else:
            vals['asset_tag'] = "AF-0001"

    return super().create(vals)