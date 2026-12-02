# 单位管理 - 接口术语集

> **模块说明**：单位（Units）管理相关接口，包括单位创建、查询、更新、删除等
> **生成时间**：2026-04-03 14:59:09
> **接口总数**：12
> **来源文件**：2 个接口文件

---

## 接口术语列表

| 术语（功能描述） | 接口方法名 | HTTP方法 | 接口路径 | 来源文件 |
|----------------|-----------|---------|---------|---------|
| 获取部门子部门信息 | `list_children_v1` | GET | - | units.py |
| 查询部门详情 | `get_unit_v1` | GET | `/api/v1/departments/search` | units.py |
| 部门搜索 | `search_unit_with_fullname_v1` | POST | `/api/v1/departments/search` | units.py |
| 批量查询部门概要信息 | `batch_get_units_v1` | POST | `/admin/v1/units:batchGet` | units.py |
| 获取部门子部门信息 | `list_children_api_v1` | GET | - | units.py |
| 查询部门详情 | `get_unit_api_v1` | GET | `/openapi/v1/units:search` | units.py |
| 部门搜索 | `search_unit_with_full_name_api_v1` | GET | `/openapi/v1/units:search` | units.py |
| 批量查询部门概要信息 | `batch_get_units_api_v1` | POST | `/openapi/v1/units:batchGet` | units.py |
| 创建部门 | `create_units_api_v1` | POST | `/openapi/v1/units` | units.py |
| 修改部门 | `modify_units_api_v1` | PATCH | - | units.py |
| 删除部门 | `delete_units_api_v1` | DELETE | - | units.py |
| 查询部门 | `get_department_api_v1` | GET | - | units.py |

---

## 接口路径速查

| 接口路径 | HTTP方法 | 功能描述 | 接口方法名 |
|---------|---------|---------|-----------|
| `/admin/v1/units:batchGet` | POST | 批量查询部门概要信息 | `batch_get_units_v1` |
| `/api/v1/departments/search` | GET | 查询部门详情 | `get_unit_v1` |
| `/api/v1/departments/search` | POST | 部门搜索 | `search_unit_with_fullname_v1` |
| `/openapi/v1/units` | POST | 创建部门 | `create_units_api_v1` |
| `/openapi/v1/units:batchGet` | POST | 批量查询部门概要信息 | `batch_get_units_api_v1` |
| `/openapi/v1/units:search` | GET | 查询部门详情 | `get_unit_api_v1` |
| `/openapi/v1/units:search` | GET | 部门搜索 | `search_unit_with_full_name_api_v1` |

---

## 来源文件

- ✅ `libs/interfaces/cgi_function/cgi_admin/units.py`
- ✅ `libs/interfaces/api_function/openapi_function/openapi_v1/units.py`
