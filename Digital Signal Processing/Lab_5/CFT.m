clear;
close all;
syms t w
syms x f0 w0 X_FT

f0 = 100; %Hz
w0 = 2*pi*f0;

BND_t = [-10/f0;10/f0]; %20 okresow
t_SMP = [BND_t(1):1/(10*f0):BND_t(2) ];
BND_w = [-3*w0;3*w0];
w_SMP = [BND_w(1):w0/10:BND_w(2) ];

x = sin(w0*t);
X_FT = fourier(x);

figure
subplot(3,1,1); ylabel('x(t)'); hold on
ezplot(x,BND_t); hold on; grid on;
%v_num = subs(x, t, t_SMP);
%n = find(abs(v_num) == inf); % plot dirac (inf)
%stem(t_SMP(n),sign(v_num(n)),'r*', 'LineWidth', 2);

subplot(3,1,2); ylabel('real(X(\omega))'); hold on
ezplot(real(X_FT), BND_w); hold on; grid on;
%v_num = subs(real(X_FT), w, w_SMP);
%n = find( abs(v_num) == inf); % plot dirac (inf)
%stem(w_SMP(n),sign(v_num(n)),'r*', 'LineWidth', 2);
    
subplot(3,1,3); ylabel('imag(X(\omega))'); hold on
ezplot(imag(X_FT), BND_w); hold on; grid on
v_num = subs(imag(X_FT), w, w_SMP);
n = find( abs(v_num) == inf ); % plot dirac (inf)
stem(w_SMP(n),pi*sign(v_num(n)),'r*', 'LineWidth', 2);
