// ############################################################################//
//                                                                             //
//    ... перезагрузить z2m, что бы конвертер применился                       //
//                                                                             //
//#############################################################################//


const reporting = require('zigbee-herdsman-converters/lib/reporting');
const exposes = require('zigbee-herdsman-converters/lib/exposes');
const e = exposes.presets;
const ea = exposes.access;
const {
    binary,
	onOff,
    enumLookup,
    numeric,
    illuminance,
	battery,
} = require('zigbee-herdsman-converters/lib/modernExtend');


const definition = {
        zigbeeModel: ['Efekta_Air_Freshener'],
        model: 'Efekta_Air_Freshener',
        vendor: 'EFEKTA',
        description: 'Automatic smart air freshener.',
	        extend: [
            onOff({
                powerOnBehavior: false,
                configureReporting: false,
            }),
			illuminance({
				illuminance_raw: true,
                access: 'STATE',
                reporting: false,
            }),
			battery({
                percentage: true,
                lowStatus: true,
                voltage: true,
                percentageReporting: false,
                voltageReporting: false,
            }),
			numeric({
                name: "freshener_interval",
                unit: "min",
                valueMin: 5,
                valueMax: 120,
                cluster: "genPowerCfg",
                attribute: {ID: 0x0201, type: 0x21},
                description: "Setting the sensor freshener_interval in minutes, by default 30 minutes",
                access: "STATE_SET",
            }),
			binary({
                name: "double_zilch",
                valueOn: ["ON", 1],
                valueOff: ["OFF", 0],
                cluster: "genPowerCfg",
                attribute: {ID: 0x0107, type: 0x10},
                description: "Вouble zilch",
                access: "STATE_SET",
            }),
			binary({
                name: "automatic_mode_by_time",
                valueOn: ["ON", 1],
                valueOff: ["OFF", 0],
                cluster: "genPowerCfg",
                attribute: {ID: 0x0102, type: 0x10},
                description: "Enabling automatic mode by time",
                access: "STATE_SET",
            }),
			binary({
                name: "automatic_mode_by_light",
                valueOn: ["ON", 1],
                valueOff: ["OFF", 0],
                cluster: "genPowerCfg",
                attribute: {ID: 0x0103, type: 0x10},
                description: "Enabling automatic mode by light",
                access: "STATE_SET",
            }),
			binary({
                name: "illuminance_report",
                valueOn: ["ON", 1],
                valueOff: ["OFF", 0],
                cluster: "msIlluminanceMeasurement",
                attribute: {ID: 0x0391, type: 0x10},
                description: "Enabling light reporting",
                access: "STATE_SET",
            }),
			numeric({
                name: 'illuminance_border',
                cluster: 'msIlluminanceMeasurement',
                attribute: {ID: 0x0390, type: 0x21},
				valueMin: 1,
                valueMax: 1000,
                description: 'Light level border',
                access: "STATE_SET",
            }),
			binary({
                name: "aerosol_can_replacing",
                valueOn: ["ON", 1],
                valueOff: ["OFF", 0],
                cluster: "genPowerCfg",
                attribute: {ID: 0x0293, type: 0x10},
                description: "Replacing the air freshener can",
                access: "STATE_SET",
            }),
			numeric({
                name: 'aerosol_can_triger_counting',
                cluster: 'genPowerCfg',
                attribute: {ID: 0x0294, type: 0x21},
                description: 'How many times did the air freshener work',
                access: "STATE_GET",
				reporting: false,
            }),
			numeric({
                name: 'aerosol_can_capasity',
                cluster: 'genPowerCfg',
                attribute: {ID: 0x0292, type: 0x20},
                description: 'Air freshener can capacity',
                access: "STATE_GET",
				reporting: false,
            }),
			binary({
                name: "night_mode_onoff",
                valueOn: ["ON", 1],
                valueOff: ["OFF", 0],
                cluster: "msIlluminanceMeasurement",
                attribute: {ID: 0x0101, type: 0x10},
                description: "Night mode",
                access: "STATE_SET",
            }),
			numeric({
                name: 'night_mode_on',
                unit: 'Hr',
                valueMin: 0,
                valueMax: 23,
                cluster: 'msIlluminanceMeasurement',
                attribute: {ID: 0x0105, type: 0x20},
                description: 'Night mode activation time',
				access: 'STATE_SET',
            }),
			numeric({
                name: 'night_mode_off',
                unit: 'Hr',
                valueMin: 0,
                valueMax: 23,
                cluster: 'msIlluminanceMeasurement',
                attribute: {ID: 0x0106, type: 0x20},
                description: 'Night mode deactivation time',
				access: 'STATE_SET',
            }),
        ],
    };

module.exports = definition;