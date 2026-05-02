clear; clc; close all;
T0 = 303.95;            % Temperatura de referencia en Kelvin (30.8 °C)
R0 = 8110;              % Resistencia a T0 en Ohmios
B = 6290.35;            % Coeficiente Beta en Kelvin
R1 = 873.38;           % Resistencia del divisor en Ohmios
Vcc = 6.0;              % Voltaje de alimentación del divisor en Voltios
T_celsius = 0:0.1:100;
T_kelvin = T_celsius + 273.15;
Rt_temp = R0 .* exp(B .* (1./T_kelvin - 1./T0));
V_salida = Vcc .* (R1 ./ (Rt_temp + R1));
% Dibujar la Gráfica 1
figure('Name', 'Voltaje Normalizado vs Temperatura', 'NumberTitle', 'off');
plot(T_celsius, V_salida, 'b-', 'LineWidth', 2);
title('Voltaje de Salida (Normalizado) vs Temperatura');
xlabel('Temperatura (^{\circ}C)');
ylabel('Voltaje de Salida V_{sal} (V)');
grid on;
delta = 0.007; % 7 mW/K (o Vatios por grado Celsius)
Potencia = delta .* (T_kelvin - T0);
Potencia = Potencia(Potencia > 0);
Rt_temp = Rt_temp(Potencia > 0);
I_mA = sqrt(Potencia ./ Rt_temp).* 1000;
V_termistor = sqrt(Potencia .* Rt_temp);
% Dibujar la Gráfica 2
figure('Name', 'Curva de Autocalentamiento V vs I', 'NumberTitle', 'off');
plot(I_mA, V_termistor, 'r-', 'LineWidth', 2);
title('Curva Característica Voltaje vs Corriente (Efecto de Autocalentamiento)');
xlabel('Corriente (mA)');
ylabel('Voltaje en el Termistor (V)');
grid on;
[V_max, idx_max] = max(V_termistor);
I_max_punto = I_mA(idx_max);
hold on;
plot(I_max_punto, V_max, 'ko', 'MarkerFaceColor', 'k', 'MarkerSize', 6);
text(I_max_punto, V_max + 1, ' Inicio de la zona de resistencia negativa', 'FontSize', 9);