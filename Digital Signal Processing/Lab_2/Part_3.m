clear
%wczytywanie pliku daneP.csv do programu
daneP = readtable("cwiczenia_A2_pliki/daneP.csv");
% a)
%wykresy każdego z kolorów
plot(daneP{1:295,1} , "r")
title("Wykres składowej czerwonej")
figure
plot(daneP{1:295,2}, "g")
title("Wykres składowej zielonej")
figure
plot(daneP{1:295,3}, "b")
title("Wykres składowej niebieskiej")

% b)
%wykres najbardziej z okresowej części z trzech wykresów stworzonych w
%podpunkcie a)
okres = daneP{180:220,2};
figure
plot(okres, "m")
title("Przebieg okresowy")

% c)
%Tworzenie krzywej wielomianowej z usuniętym trendem i tworzenie wykresów
%zgodnie z poleceniem
x = 1:1:length(okres);
st_wielomianu = 10; 
fit_err = ones(10,1);
for i=1:1:st_wielomianu
    [p, S, mu] = polyfit(x,okres,i);
    y = polyval(p,x,[],mu);
    err = norm(okres' - y); 
    fit_err(i) = err;
end

[Value, Index] = min(fit_err);
[p, S, mu] = polyfit(x,okres,Index);
y = polyval(p,x,[],mu); 
roznica = okres' - y; 

figure
plot(x,okres,x,y)
xlabel("Probka")
ylabel('Wartosc Sygnalu')
title('Przebieg z zaprezentowaną dopasowaną linią trendu')

figure
plot(x, roznica)
xlabel("Probka")
ylabel('Wartosc Sygnalu')
title('Przebieg sygnału z usuniętym trendem')

% d)
%Szukanie częstotliwości charakterystycznej za pomocą szybkiej transformaty
%furiera 
Fs = 295*2;
T = 1/Fs;
L = length(roznica);
t = (0:L-1)*T;
Y = fft(roznica);
Y2 = abs(Y/L);
Y1 = Y2(1:L/2+1);
Y1(2:end-1) = 2*Y1(2:end-1);
f = Fs/L*(0:(L/2));
figure
plot(f,Y1)
title("Analiza FFT z usunietym trendem")
xlabel("Czestotliwosc f[Hz]")
ylabel("|FFT|")
[max_freq, index_freq] = max(Y1); 
text(f(index_freq), max_freq, sprintf('------ Fc = %0.2f [Hz]', f(index_freq)))