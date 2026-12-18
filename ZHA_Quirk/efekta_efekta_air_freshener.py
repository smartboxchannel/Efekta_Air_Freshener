"""ZHA quirk for EfektaLab Efekta_Air_Freshener."""

import zigpy.types as t
from zhaquirks.clusters import CustomCluster
from zigpy.zcl.foundation import BaseAttributeDefs, ZCLAttributeDef
from zigpy.zcl.clusters.general import PowerConfiguration
from zigpy.zcl.clusters.measurement import IlluminanceMeasurement
from zhaquirks.builder import QuirkBuilder, ReportingConfig

class EfektaAirFreshenerCluster0001Endpoint1(CustomCluster, PowerConfiguration):
    cluster_id = 0x0001

    class AttributeDefs(PowerConfiguration.AttributeDefs):
        freshener_interval = ZCLAttributeDef(id=0x0201, type=t.uint16_t, access='rw')
        double_spray = ZCLAttributeDef(id=0x0107, type=t.Bool, access='rw')
        automatic_mode_by_time = ZCLAttributeDef(id=0x0102, type=t.Bool, access='rw')
        automatic_mode_by_light = ZCLAttributeDef(id=0x0103, type=t.Bool, access='rw')
        aerosol_can_replacing = ZCLAttributeDef(id=0x0293, type=t.Bool, access='rw')
        aerosol_can_trigger_counter = ZCLAttributeDef(id=0x0294, type=t.uint16_t, access='rw')
        aerosol_can_capasity = ZCLAttributeDef(id=0x0292, type=t.uint16_t, access='rw')

class EfektaAirFreshenerCluster0400Endpoint1(CustomCluster, IlluminanceMeasurement):
    cluster_id = 0x0400

    class AttributeDefs(IlluminanceMeasurement.AttributeDefs):
        illuminance_border = ZCLAttributeDef(id=0x0390, type=t.uint16_t, access='rw')
        illuminance_report = ZCLAttributeDef(id=0x0391, type=t.Bool, access='rw')
        night_mode_onoff = ZCLAttributeDef(id=0x0101, type=t.Bool, access='rw')
        night_mode_on = ZCLAttributeDef(id=0x0105, type=t.uint8_t, access='rw')
        night_mode_off = ZCLAttributeDef(id=0x0106, type=t.uint8_t, access='rw')

(
    QuirkBuilder('EfektaLab', 'Efekta_Air_Freshener')
    .friendly_name(model='Efekta_Air_Freshener', manufacturer='EfektaLab')
    .replaces(EfektaAirFreshenerCluster0001Endpoint1, endpoint_id=1)
    .replaces(EfektaAirFreshenerCluster0400Endpoint1, endpoint_id=1)
    .prevent_default_entity_creation(endpoint_id=1, cluster_id=0x0001, unique_id_suffix='1-1')
    .prevent_default_entity_creation(endpoint_id=1, cluster_id=0x0400, unique_id_suffix='1-1024')
    .sensor(
        'measured_value',
            cluster_id=0x0400,
            endpoint_id=1,
            translation_key='measured_value',
            fallback_name='Illuminance',
            unique_id_suffix='measured_value',
            unit='raw',
            state_class='measurement',
    )
    .sensor(
        'battery_percentage_remaining',
            cluster_id=0x0001,
            endpoint_id=1,
            fallback_name='Battery',
            unique_id_suffix='battery',
            device_class='battery',
            unit='%',
            divisor=2,
            state_class='measurement',
            reporting_config=ReportingConfig(
                min_interval=3600,
                max_interval=21600,
                reportable_change=2,
            ),
    )
    .number(
        'freshener_interval',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Freshener_interval',
            fallback_name='Freshener_interval',
            unique_id_suffix='Freshener_interval',
            unit='min',
            min_value=5.0,
            max_value=120.0,
            step=1.0,
    )
    .number(
        'illuminance_border',
            cluster_id=0x0400,
            endpoint_id=1,
            translation_key='Illuminance_border',
            fallback_name='Illuminance_border',
            unique_id_suffix='Illuminance_border',
            unit='raw',
            min_value=1.0,
            max_value=1000.0,
            step=1.0,
    )
    .switch(
        'double_spray',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Double_spray',
            fallback_name='Double_spray',
            unique_id_suffix='Double_spray',
    )
    .switch(
        'automatic_mode_by_time',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Automatic_mode_by_time',
            fallback_name='Automatic_mode_by_time',
            unique_id_suffix='Automatic_mode_by_time',
    )
    .switch(
        'automatic_mode_by_light',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Automatic_mode_by_light',
            fallback_name='Automatic_mode_by_light',
            unique_id_suffix='Automatic_mode_by_light',
    )
    .switch(
        'illuminance_report',
            cluster_id=0x0400,
            endpoint_id=1,
            translation_key='Illuminance_report',
            fallback_name='Illuminance_report',
            unique_id_suffix='Illuminance_report',
    )
    .switch(
        'aerosol_can_replacing',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Aerosol_can_replacing',
            fallback_name='Aerosol_can_replacing',
            unique_id_suffix='Aerosol_can_replacing',
    )
    .switch(
        'night_mode_onoff',
            cluster_id=0x0400,
            endpoint_id=1,
            translation_key='Night_mode_onoff',
            fallback_name='Night_mode_onoff',
            unique_id_suffix='Night_mode_onoff',
    )
    .sensor(
        'aerosol_can_trigger_counter',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Aerosol_can_trigger_counter',
            fallback_name='Aerosol_can_trigger_counter',
            unique_id_suffix='Aerosol_can_trigger_counter',
            unit='triggers',
    )
    .sensor(
        'aerosol_can_capasity',
            cluster_id=0x0001,
            endpoint_id=1,
            translation_key='Aerosol_can_capasity',
            fallback_name='Aerosol_can_capasity',
            unique_id_suffix='Aerosol_can_capasity',
            unit='%',
    )
    .number(
        'night_mode_on',
            cluster_id=0x0400,
            endpoint_id=1,
            translation_key='Night_mode_on',
            fallback_name='Night_mode_on',
            unique_id_suffix='Night_mode_on',
            unit='h',
            min_value=0.0,
            max_value=23.0,
            step=1.0,
    )
    .number(
        'night_mode_off',
            cluster_id=0x0400,
            endpoint_id=1,
            translation_key='Night_mode_off',
            fallback_name='Night_mode_off',
            unique_id_suffix='Night_mode_off',
            unit='h',
            min_value=0.0,
            max_value=23.0,
            step=1.0,
    )
    .add_to_registry()
)
