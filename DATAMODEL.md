# `generators` data model

Classes of the `generators` module and their published properties, generated from `DATAMODEL.json` by `.github/datamodel.py`; don't edit this file, run `python3 .github/datamodel.py` instead.

Members are `type name [unit]`; an `object` property shows the class it refers to as `object~class~` when it refers to one class. Solid arrows are published inheritance (gridlabd `PT_INHERIT`): the class has its parent's properties. Dotted arrows are `object` properties that refer to another class of the module shown in the same diagram, labeled with the names of those properties. A parent class shown without members is drawn in full in another diagram. `DATAMODEL.json` has the keywords, flags, defaults, and descriptions.

## Overview

All the classes, with inheritance and references, without their members.

```mermaid
classDiagram
    direction LR
    class diesel_dg
    class windturb_dg
    class inverter
    class battery
    class solar
```

## Classes

The classes with their published properties.

```mermaid
classDiagram
    direction LR
    class diesel_dg {
        enumeration Gen_mode
        enumeration Gen_status
        enumeration Gen_type
        double pf
        double GenElecEff
        complex TotalOutputPow [VA]
        double TotalRealPow [W]
        double TotalReacPow [VAr]
        double speed [1/min]
        double cylinders
        double stroke
        double torque [N*m]
        double pressure [N/m^2]
        double time_operation [min]
        double fuel [kg]
        double w_coolingwater [kg]
        double inlet_temperature [degC]
        double outlet_temperature [degC]
        double air_fuel [kg]
        double room_temperature [degC]
        double exhaust_temperature [degC]
        double cylinder_length [m]
        double cylinder_radius [m]
        double brake_diameter [m]
        double calotific_fuel [kJ/kg]
        double steam_exhaust [kg]
        double specific_heat_steam [kJ/kg/K]
        double specific_heat_dry [kJ/kg/K]
        double indicated_hp [W]
        double brake_hp [W]
        double thermal_efficiency
        double energy_supplied [kJ]
        double heat_equivalent_ip [kJ]
        double energy_coolingwater [kJ]
        double mass_exhaustgas [kg]
        double energy_exhaustgas [kJ]
        double energy_steam [kJ]
        double total_energy_exhaustgas [kJ]
        double unaccounted_energyloss [kJ]
        double Pconv [kW]
        double Rated_V [V]
        double Rated_VA [VA]
        complex power_out_A [VA]
        complex power_out_B [VA]
        complex power_out_C [VA]
        double Rs
        double Xs
        double Rg
        double Xg
        complex voltage_A [V]
        complex voltage_B [V]
        complex voltage_C [V]
        complex current_A [A]
        complex current_B [A]
        complex current_C [A]
        complex EfA [V]
        complex EfB [V]
        complex EfC [V]
        double omega_ref [rad/s]
        double inertia
        double damping
        double number_poles
        double Ra [pu]
        double Xd [pu]
        double Xq [pu]
        double Xdp [pu]
        double Xqp [pu]
        double Xdpp [pu]
        double Xqpp [pu]
        double Xl [pu]
        double Tdp [s]
        double Tdop [s]
        double Tqop [s]
        double Tdopp [s]
        double Tqopp [s]
        double Ta [s]
        complex X0 [pu]
        complex X2 [pu]
        double rotor_speed_convergence [rad]
        double voltage_convergence [V]
        bool rotor_speed_convergence_enabled
        bool voltage_magnitude_convergence_enabled
        double rotor_angle [rad]
        double rotor_speed [rad/s]
        double field_voltage [pu]
        double flux1d [pu]
        double flux2q [pu]
        complex EpRotated [pu]
        complex VintRotated [pu]
        complex Eint_A [V]
        complex Eint_B [V]
        complex Eint_C [V]
        complex Irotated [pu]
        complex pwr_electric [VA]
        double pwr_mech [W]
        double torque_mech [N*m]
        double torque_elec [N*m]
        double wref [pu]
        double vset [pu]
        double Pref [pu]
        double Qref [pu]
        enumeration Exciter_type
        double KA [pu]
        double TA [s]
        double TB [s]
        double TC [s]
        double EMAX [pu]
        double EMIN [pu]
        double Vterm_max [pu]
        double Vterm_min [pu]
        double bias
        double xe
        double xb
        double x_cvr1
        double x_cvr2
        double Vref
        enumeration CVR_mode
        double P_CONSTANT_ki
        double P_CONSTANT_kp
        bool Exciter_Q_constant_mode
        double Exciter_Q_constant_ki
        double Exciter_Q_constant_kp
        double P_CONSTANT_Pref [pu]
        double Exciter_Q_constant_Qref [pu]
        bool CVR_enabled
        double CVR_ki_cvr
        double CVR_kp_cvr
        double CVR_kd_cvr
        double CVR_kt_cvr
        double CVR_kw_cvr
        bool CVR_PI
        bool CVR_PID
        double vset_EMAX
        double vset_EMIN
        double CVR_Kd1
        double CVR_Kd2
        double CVR_Kd3
        double CVR_Kn1
        double CVR_Kn2
        double vset_delta_MAX
        double vset_delta_MIN
        double vadd
        double vadd_a
        enumeration Governor_type
        double DEGOV1_R [pu]
        double DEGOV1_T1 [s]
        double DEGOV1_T2 [s]
        double DEGOV1_T3 [s]
        double DEGOV1_T4 [s]
        double DEGOV1_T5 [s]
        double DEGOV1_T6 [s]
        double DEGOV1_K [pu]
        double DEGOV1_TMAX [pu]
        double DEGOV1_TMIN [pu]
        double DEGOV1_TD [s]
        double DEGOV1_x1
        double DEGOV1_x2
        double DEGOV1_x4
        double DEGOV1_x5
        double DEGOV1_x6
        double DEGOV1_throttle
        double GAST_R [pu]
        double GAST_T1 [s]
        double GAST_T2 [s]
        double GAST_T3 [s]
        double GAST_AT [s]
        double GAST_KT [pu]
        double GAST_VMAX [pu]
        double GAST_VMIN [pu]
        double GAST_x1
        double GAST_x2
        double GAST_x3
        double GAST_throttle
        double GGOV1_R [pu]
        int32 GGOV1_Rselect
        double GGOV1_Tpelec [s]
        double GGOV1_maxerr
        double GGOV1_minerr
        double GGOV1_Kpgov
        double GGOV1_Kigov
        double GGOV1_Kdgov
        double GGOV1_Tdgov [s]
        double GGOV1_vmax
        double GGOV1_vmin
        double GGOV1_Tact
        double GGOV1_Kturb
        double GGOV1_wfnl [pu]
        double GGOV1_Tb [s]
        double GGOV1_Tc [s]
        int32 GGOV1_Fuel_lag
        double GGOV1_Teng
        double GGOV1_Tfload
        double GGOV1_Kpload
        double GGOV1_Kiload
        double GGOV1_Ldref [pu]
        double GGOV1_Dm [pu]
        double GGOV1_ropen [pu/s]
        double GGOV1_rclose [pu/s]
        double GGOV1_Kimw
        double GGOV1_Pmwset [MW]
        double GGOV1_aset [pu/s]
        double GGOV1_Ka
        double GGOV1_Ta [s]
        double GGOV1_db
        double GGOV1_Tsa [s]
        double GGOV1_Tsb [s]
        bool GGOV1_Load_Limit_enable
        bool GGOV1_Acceleration_Limit_enable
        bool GGOV1_PID_enable
        double GGOV1_fsrt
        double GGOV1_fsra
        double GGOV1_fsrn
        double GGOV1_speed_error [pu]
        double GGOV1_x1
        double GGOV1_x2
        double GGOV1_x2a
        double GGOV1_x3
        double GGOV1_x3a
        double GGOV1_x4
        double GGOV1_x4a
        double GGOV1_x4b
        double GGOV1_x5
        double GGOV1_x5a
        double GGOV1_x5b
        double GGOV1_x6
        double GGOV1_x7
        double GGOV1_x7a
        double GGOV1_x8
        double GGOV1_x8a
        double GGOV1_x9
        double GGOV1_x9a
        double GGOV1_x10
        double GGOV1_x10a
        double GGOV1_x10b
        double GGOV1_ValveStroke
        double GGOV1_FuelFlow
        double GGOV1_GovOutPut
        double GGOV1_RselectValue
        double GGOV1_fsrtNoLim
        double GGOV1_err2
        double GGOV1_err2a
        double GGOV1_err3
        double GGOV1_err4
        double GGOV1_err7
        double GGOV1_LowValSelect1
        double GGOV1_LowValSelect
        double P_CONSTANT_Tpelec [s]
        double P_CONSTANT_Tact
        double P_CONSTANT_Kturb
        double P_CONSTANT_wfnl [pu]
        double P_CONSTANT_Tb [s]
        double P_CONSTANT_Tc [s]
        double P_CONSTANT_Teng
        double P_CONSTANT_ropen [pu/s]
        double P_CONSTANT_rclose [pu/s]
        double P_CONSTANT_Kimw
        double P_CONSTANT_x1
        double P_CONSTANT_x4
        double P_CONSTANT_x4a
        double P_CONSTANT_x4b
        double P_CONSTANT_x5
        double P_CONSTANT_x5a
        double P_CONSTANT_x5b
        double P_CONSTANT_x_Pconstant
        double P_CONSTANT_err4
        double P_CONSTANT_ValveStroke
        double P_CONSTANT_FuelFlow
        double P_CONSTANT_GovOutPut
        bool fuelEmissionCal
        double outputEnergy
        double FuelUse
        double efficiency
        double CO2_emission
        double SOx_emission
        double NOx_emission
        double PM10_emission
        double frequency_deviation
        double frequency_deviation_energy
        double frequency_deviation_max
        double realPowerChange
        double ratio_f_p
        set phases
    }
    class windturb_dg {
        enumeration Gen_status
        enumeration Gen_type
        enumeration Gen_mode
        enumeration Turbine_Model
        double turbine_height [m]
        double roughness_length_factor
        double blade_diam [m]
        double blade_diameter [m]
        double cut_in_ws [m/s]
        double cut_out_ws [m/s]
        double ws_rated [m/s]
        double ws_maxcp [m/s]
        double Cp_max [pu]
        double Cp_rated [pu]
        double Cp [pu]
        double Rated_VA [VA]
        double Rated_V [V]
        double Pconv [W]
        double P_converted [W]
        double GenElecEff [%]
        double generator_efficiency [%]
        double TotalRealPow [W]
        double total_real_power [W]
        double TotalReacPow [VA]
        double total_reactive_power [VA]
        complex power_A [VA]
        complex power_B [VA]
        complex power_C [VA]
        double WSadj [m/s]
        double wind_speed_adjusted [m/s]
        double Wind_Speed [m/s]
        double wind_speed [m/s]
        double air_density [kg/m^3]
        double R_stator [pu.Ohm]
        double X_stator [pu.Ohm]
        double R_rotor [pu.Ohm]
        double X_rotor [pu.Ohm]
        double R_core [pu.Ohm]
        double X_magnetic [pu.Ohm]
        double Max_Vrotor [pu.V]
        double Min_Vrotor [pu.V]
        double Rs [pu.Ohm]
        double Xs [pu.Ohm]
        double Rg [pu.Ohm]
        double Xg [pu.Ohm]
        double Max_Ef [pu.V]
        double Min_Ef [pu.V]
        double pf [pu]
        double power_factor [pu]
        complex voltage_A [V]
        complex voltage_B [V]
        complex voltage_C [V]
        complex current_A [A]
        complex current_B [A]
        complex current_C [A]
        complex EfA [V]
        complex EfB [V]
        complex EfC [V]
        complex Vrotor_A [V]
        complex Vrotor_B [V]
        complex Vrotor_C [V]
        complex Irotor_A [V]
        complex Irotor_B [V]
        complex Irotor_C [V]
        set phases
    }
    class inverter {
        enumeration inverter_type
        enumeration four_quadrant_control_mode
        enumeration pf_reg
        enumeration generator_status
        enumeration generator_mode
        double inverter_convergence_criterion
        complex V_In [V]
        complex I_In [A]
        complex VA_In [VA]
        complex VA_Out [VA]
        double Vdc [V]
        complex phaseA_V_Out [V]
        complex phaseB_V_Out [V]
        complex phaseC_V_Out [V]
        complex phaseA_I_Out [V]
        complex phaseB_I_Out [V]
        complex phaseC_I_Out [V]
        complex power_A [VA]
        complex power_B [VA]
        complex power_C [VA]
        complex curr_VA_out_A [VA]
        complex curr_VA_out_B [VA]
        complex curr_VA_out_C [VA]
        complex prev_VA_out_A [VA]
        complex prev_VA_out_B [VA]
        complex prev_VA_out_C [VA]
        double P_Out [VA]
        double Q_Out [VAr]
        double power_in [W]
        double rated_power [VA]
        double rated_battery_power [W]
        double inverter_efficiency
        double battery_soc [pu]
        double soc_reserve [pu]
        double power_factor [unit]
        bool islanded_state
        double nominal_frequency [Hz]
        double Pref
        double Qref
        double kpd
        double kpq
        double kid
        double kiq
        double kdd
        double kdq
        double epA
        double epB
        double epC
        double eqA
        double eqB
        double eqC
        double delta_epA
        double delta_epB
        double delta_epC
        double delta_eqA
        double delta_eqB
        double delta_eqC
        double mdA
        double mdB
        double mdC
        double mqA
        double mqB
        double mqC
        double delta_mdA
        double delta_mdB
        double delta_mdC
        double delta_mqA
        double delta_mqB
        double delta_mqC
        complex IdqA
        complex IdqB
        complex IdqC
        double Tfreq_delay
        bool inverter_droop_fp
        double R_fp
        double Tvol_delay
        bool inverter_droop_vq
        double R_vq
        double Tp_delay
        double Tq_delay
        complex VSI_Rfilter [pu]
        complex VSI_Xfilter [pu]
        enumeration VSI_mode
        double VSI_freq
        double ki_Vterminal
        double kp_Vterminal
        bool enable_ramp_rates_real
        double max_ramp_up_real [W/s]
        double max_ramp_down_real [W/s]
        bool enable_ramp_rates_reactive
        double max_ramp_up_reactive [VAr/s]
        double max_ramp_down_reactive [VAr/s]
        enumeration dynamic_model_mode
        bool enable_1547_checks
        double reconnect_time [s]
        bool inverter_1547_status
        enumeration IEEE_1547_version
        double over_freq_high_cutout [Hz]
        double over_freq_high_disconenct_time [s]
        double over_freq_low_cutout [Hz]
        double over_freq_low_disconenct_time [s]
        double under_freq_high_cutout [Hz]
        double under_freq_high_disconenct_time [s]
        double under_freq_low_cutout [Hz]
        double under_freq_low_disconenct_time [s]
        double under_voltage_low_cutout [pu]
        double under_voltage_middle_cutout [pu]
        double under_voltage_high_cutout [pu]
        double over_voltage_low_cutout [pu]
        double over_voltage_high_cutout [pu]
        double under_voltage_low_disconnect_time [s]
        double under_voltage_middle_disconnect_time [s]
        double under_voltage_high_disconnect_time [s]
        double over_voltage_low_disconnect_time [s]
        double over_voltage_high_disconnect_time [s]
        enumeration IEEE_1547_trip_method
        set phases
        bool use_multipoint_efficiency
        enumeration inverter_manufacturer
        double maximum_dc_power
        double maximum_dc_voltage
        double minimum_dc_power
        double c_0
        double c_1
        double c_2
        double c_3
        object sense_object
        double max_charge_rate [W]
        double max_discharge_rate [W]
        double charge_on_threshold [W]
        double charge_off_threshold [W]
        double discharge_on_threshold [W]
        double discharge_off_threshold [W]
        double excess_input_power [W]
        double charge_lockout_time [s]
        double discharge_lockout_time [s]
        double pf_reg_activate
        double pf_reg_deactivate
        double pf_target
        double pf_reg_high
        double pf_reg_low
        double pf_reg_activate_lockout_time [s]
        bool disable_volt_var_if_no_input_power
        double delay_time [s]
        double max_var_slew_rate [VAr/s]
        double max_pwr_slew_rate [W/s]
        char1024 volt_var_sched
        char1024 freq_pwr_sched
        double charge_threshold [W]
        double discharge_threshold [W]
        double group_max_charge_rate [W]
        double group_max_discharge_rate [W]
        double group_rated_power [W]
        double V_base [V]
        double V1 [pu]
        double Q1 [pu]
        double V2 [pu]
        double Q2 [pu]
        double V3 [pu]
        double Q3 [pu]
        double V4 [pu]
        double Q4 [pu]
        double volt_var_control_lockout [s]
    }
    class battery {
        enumeration generator_mode
        enumeration additional_controls
        enumeration generator_status
        enumeration rfb_size
        enumeration power_type
        enumeration battery_state
        double number_battery_state_changes
        double monitored_power [W]
        double power_set_high [W]
        double power_set_low [W]
        double power_set_high_highT [W]
        double power_set_low_highT [W]
        double check_power_low [W]
        double check_power_high [W]
        double voltage_set_high [V]
        double voltage_set_low [V]
        double deadband [V]
        double sensitivity
        double high_temperature [degF]
        double midpoint_temperature [degF]
        double low_temperature [degF]
        double scheduled_power [W]
        double Rinternal [Ohm]
        double V_Max [V]
        complex I_Max [A]
        double E_Max [Wh]
        double P_Max [W]
        double power_factor
        double Energy [Wh]
        double efficiency [unit]
        double base_efficiency [unit]
        double parasitic_power_draw [W]
        complex V_Out [V]
        complex I_Out [A]
        complex VA_Out [VA]
        complex V_In [V]
        complex I_In [A]
        complex V_Internal [V]
        complex I_Internal [A]
        complex I_Prev [A]
        double power_transferred
        bool use_internal_battery_model
        enumeration battery_type
        double nominal_voltage [V]
        double rated_power [W]
        double battery_capacity [Wh]
        double round_trip_efficiency [pu]
        double state_of_charge [pu]
        double battery_load [W]
        double reserve_state_of_charge [pu]
    }
    class solar {
        enumeration generator_mode
        enumeration generator_status
        enumeration panel_type
        enumeration power_type
        enumeration INSTALLATION_TYPE
        enumeration SOLAR_TILT_MODEL
        enumeration SOLAR_POWER_MODEL
        double a_coeff
        double b_coeff [s/m]
        double dT_coeff [m^2*degC/kW]
        double T_coeff [%/degC]
        double NOCT [degF]
        double Tmodule [degF]
        double Tambient [degC]
        double wind_speed [mph]
        double ambient_temperature [degF]
        double Insolation [W/sf]
        double Rinternal [Ohm]
        double Rated_Insolation [W/sf]
        double Pmax_temp_coeff
        double Voc_temp_coeff
        complex V_Max [V]
        complex Voc_Max [V]
        complex Voc [V]
        double efficiency [unit]
        double area [sf]
        double soiling [pu]
        double derating [pu]
        double Tcell [degC]
        double rated_power [W]
        complex P_Out [kW]
        complex V_Out [V]
        complex I_Out [A]
        complex VA_Out [VA]
        object~climate.climate~ weather
        double shading_factor [pu]
        double tilt_angle [deg]
        double orientation_azimuth [deg]
        bool latitude_angle_fix
        enumeration orientation
    }
```
