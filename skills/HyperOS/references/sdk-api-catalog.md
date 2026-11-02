# SDK静态请求路径目录

APK11.8.707原bundle定向AST发现117个不同的静态endpoint；不包括动态拼接路径，不表示云端可调用或取得授权。参数键是调用点的局部字面量键，不是完整schema；空项表示该位置通过变量传递。此目录只列路径和定位，不含身份/请求秘密。

完整宿主桥接调用见[机器索引](../evidence/sdk-api-inventory.json)，使用前先读[API与状态](api-and-state.md)。

| endpoint | 参数键（局部） | 首个原bundle定位 |
| --- | --- | --- |
| `/device/batchdevicedatas` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11823 |
| `/device/blelockbindinfo` | `did` | `miot-sdk/service/smarthome.js`:11779 |
| `/device/delsetting` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11543 |
| `/device/deviceinfo` | `dids`, `get_first_bind_time`, `get_multi_device_online_status`, `get_online_status`, `get_ssid`, `get_sub_relation` | `miot-sdk/service/smarthome.js`:12295 |
| `/device/event` | `datas`, `did` | `miot-sdk/service/smarthome.js`:11387 |
| `/device/getThirdConfig` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11836 |
| `/device/get_utc_time` | 变量/未展开 | `miot-sdk/Service.js`:10263 |
| `/device/getsetting` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11504 |
| `/device/setsetting` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11530 |
| `/home/checkversion` | `did`, `pid` | `miot-sdk/service/smarthome.js`:10862 |
| `/home/device_list` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11720 |
| `/home/devupgrade` | `did`, `pid` | `miot-sdk/service/smarthome.js`:11187 |
| `/home/genfilepresignedurl` | 变量/未展开 | `miot-sdk/host/file.js`:6467 |
| `/home/genpresignedurl` | 变量/未展开 | `miot-sdk/host/file.js`:6431 |
| `/home/getcountry` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11766 |
| `/home/getfileurl` | `obj_name` | `miot-sdk/host/file.js`:6480 |
| `/home/getmapfileurl` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11673 |
| `/home/getrobomapurl` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11686 |
| `/home/latest_version` | `model` | `miot-sdk/service/smarthome.js`:11016 |
| `/home/multi_checkversion` | `dids` | `miot-sdk/service/smarthome.js`:11007 |
| `/home/profile` | `id` | `miot-sdk/service/security.js`:13013 |
| `/home/profiles` | `uids` | `miot-sdk/service/smarthome.js`:10820 |
| `/home/virtualdevicectr` | `masterDid`, `type` | `miot-sdk/device/WifiDevice.js`:59725 |
| `/miotspec/action` | `params` | `miot-sdk/service/spec.js`:22032 |
| `/miotspec/prop/get` | `datasource`, `params` | `miot-sdk/service/spec.js`:21994 |
| `/miotspec/prop/set` | `params` | `miot-sdk/service/spec.js`:22013 |
| `/scene/delete` | `us_id` | `miot-sdk/service/scene.js`:2752 |
| `/scene/edit` | 变量/未展开 | `miot-sdk/service/scene.js`:2687 |
| `/scene/get` | `us_id` | `miot-sdk/service/scene.js`:2712 |
| `/scene/history` | 变量/未展开 | `miot-sdk/service/scene.js`:2998 |
| `/scene/idfy_edit` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12082 |
| `/scene/idfy_get` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12069 |
| `/scene/list` | 变量/未展开 | `miot-sdk/service/scene.js`:2891 |
| `/scene/start` | `us_id` | `miot-sdk/service/scene.js`:2734 |
| `/scene/tplv2` | 变量/未展开 | `miot-sdk/service/scene.js`:3063 |
| `/v2/api/aivs` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11491 |
| `/v2/device/auto_upgrade_list` | `dids` | `miot-sdk/service/smarthome.js`:12423 |
| `/v2/device/batch_set_props` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11797 |
| `/v2/device/bledevice_info` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12263 |
| `/v2/device/blt_get_beaconkey` | `_t`, `did`, `pdid` | `miot-sdk/device/interconnection.js`:63419 |
| `/v2/device/check_device_version_v2` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11125 |
| `/v2/device/del_extra_data` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11429 |
| `/v2/device/devicerssi` | `dids`, `type` | `miot-sdk/device/WifiDevice.js`:58740 |
| `/v2/device/get_auto_upgrade_config` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11232 |
| `/v2/device/get_extra_data` | `did`, `immutable`, `keys` | `miot-sdk/service/smarthome.js`:11442 |
| `/v2/device/get_firmware_history` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11277 |
| `/v2/device/getsettingv2` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11517 |
| `/v2/device/latest_ver` | `did` | `miot-sdk/service/smarthome.js`:11031 |
| `/v2/device/multi_button_template` | `model` | `miot-sdk/hooks/useMemberSetInfo.js`:97782 |
| `/v2/device/multi_check_device_version` | `app_level`, `check_reqs`, `platform` | `miot-sdk/service/smarthome.js`:11059 |
| `/v2/device/range_get_extra_data` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11416 |
| `/v2/device/set_extra_data` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11403 |
| `/v2/device/set_props` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11810 |
| `/v2/device/switch_subclass` | 变量/未展开 | `miot-sdk/ui/SwitchIfttt/AutomationControl/components/BaseSwitchComponent.js`:142113 |
| `/v2/device/update_membership` | `did`, `update_fields` | `miot-sdk/hooks/useSwitchInfo.js`:127380 |
| `/v2/groupv2/create` | `member_dids`, `member_tags`, `name` | `miot-sdk/service/smarthome.js`:12321 |
| `/v2/groupv2/query_status` | `group_did` | `miot-sdk/service/smarthome.js`:12338 |
| `/v2/groupv2/query_tags` | `group_did` | `miot-sdk/service/smarthome.js`:12353 |
| `/v2/home/device_split_merge` | `did`, `pattern` | `miot-sdk/ui/CommonSetting/CommonSetting.js`:25079 |
| `/v2/home/device_support_split` | `dids` | `miot-sdk/ui/CommonSetting/CommonSetting.js`:24702 |
| `/v2/home/genpresignedurl_v3` | 变量/未展开 | `miot-sdk/host/file.js`:6449 |
| `/v2/home/get_interim_file_url` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11978 |
| `/v2/home/getfileurl_v3` | `obj_name` | `miot-sdk/host/file.js`:6495 |
| `/v2/home/range_get_open_config` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12017 |
| `/v2/home/standard_consumable_items` | `dids` | `miot-sdk/service/smarthome.js`:12654 |
| `/v2/ircode/area/area_id` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22528 |
| `/v2/ircode/area/city/areas` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22580 |
| `/v2/ircode/area/lineups` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22541 |
| `/v2/ircode/area/province/cities` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22554 |
| `/v2/ircode/area/provinces/china` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22567 |
| `/v2/ircode/brand` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22775 |
| `/v2/ircode/categories` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22515 |
| `/v2/ircode/category/brands` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22606 |
| `/v2/ircode/controller/functions` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22736 |
| `/v2/ircode/controller/keys` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22749 |
| `/v2/ircode/iptv/brands` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22593 |
| `/v2/irdevice/controller/add` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22619 |
| `/v2/irdevice/controller/del` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22658 |
| `/v2/irdevice/controller/info` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22762 |
| `/v2/irdevice/controller/key/click` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22723 |
| `/v2/irdevice/controller/key/del` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22710 |
| `/v2/irdevice/controller/key/update` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22697 |
| `/v2/irdevice/controller/keys` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22684 |
| `/v2/irdevice/controller/keys/set` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22632 |
| `/v2/irdevice/controller/update` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22671 |
| `/v2/irdevice/controllers` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22502 |
| `/v2/irdevice/send_key` | 变量/未展开 | `miot-sdk/service/ircontroller.js`:22645 |
| `/v2/miotspec-v3/get_property_report_config` | `params`, `version` | `miot-sdk/service/spec.js`:22080 |
| `/v2/miotspec-v3/set_property_report_config` | `params`, `version` | `miot-sdk/service/spec.js`:22257 |
| `/v2/miotspec/prop_changed` | 变量/未展开 | `miot-sdk/service/spec.js`:22047 |
| `/v2/nfckey/bind_nfc_card` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12030 |
| `/v2/nfckey/create_se_session` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12211 |
| `/v2/nfckey/get_nfc_card` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12043 |
| `/v2/nfckey/handle_se_response` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12250 |
| `/v2/nfckey/replace_se_isdkey` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12224 |
| `/v2/nfckey/reset_lock_primarykey` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12237 |
| `/v2/plugin/fetch_plugin` | `latest_req`, `stand_plugins` | `miot-sdk/utils/protocol-helper.js`:52521 |
| `/v2/plugin/get_customize_service` | `plugin_id`, `plugin_version` | `miot-sdk/utils/get-custom-settings.js`:94780 |
| `/v2/plugin/get_operate_configuration` | 变量/未展开 | `miot-sdk/utils/get-promotions.js`:96401 |
| `/v2/plugin/get_protocol` | 变量/未展开 | `miot-sdk/service/smarthome.js`:10904 |
| `/v2/product/get_brand_details` | `brand_ids` | `miot-sdk/service/smarthome.js`:12734 |
| `/v2/product/get_product_brands` | 变量/未展开 | `miot-sdk/hooks/useDeviceService.js`:98745 |
| `/v2/share/del_ble_lock_share` | 变量/未展开 | `miot-sdk/device/bluetooth/LockDevice.js`:60063 |
| `/v2/share/get_ble_lock_info` | 变量/未展开 | `miot-sdk/device/bluetooth/LockDevice.js`:60050 |
| `/v2/third/synccall` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11849 |
| `/v2/user/create_member` | `info`, `type` | `miot-sdk/service/smarthome.js`:12108 |
| `/v2/user/get_common_config` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12394 |
| `/v2/user/get_device_data_raw` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12198 |
| `/v2/user/get_member` | `type` | `miot-sdk/service/smarthome.js`:12157 |
| `/v2/user/get_privacy_changes` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12538 |
| `/v2/user/get_user_device_data` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11582 |
| `/v2/user/get_user_device_log` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11608 |
| `/v2/user/getuserdevicedatatab` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12004 |
| `/v2/user/remove_member` | `member_id`, `type` | `miot-sdk/service/smarthome.js`:12141 |
| `/v2/user/set_common_config` | 变量/未展开 | `miot-sdk/service/smarthome.js`:12381 |
| `/v2/user/statistics` | 变量/未展开 | `miot-sdk/service/smarthome.js`:11458 |
| `/v2/user/update_member` | `info`, `member_id`, `type` | `miot-sdk/service/smarthome.js`:12124 |
