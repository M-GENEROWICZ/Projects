clc
clear

% a)
R = randn(3);
A = uint32(100);
B = uint32(R) * A;
whos;

% b)
first = "Ćwiczenie 2";
sec = "laboratorium 1";
str3 = strvcat(first, sec);
str3
char(first +newline+sec) 

% c)
str1 = 'Krasnoludy przeszły przez rzekę w bród, nie zamoczywszy swych bród i do tego zmywszy ze swych nóg brud';
exp = 'b[a-zA-Z][^u]d';
regexp(str1 ,exp)
regexp(str1 ,exp, 'match')


% d)
tab = {123, 'abcd'; rand(3), 0.1};
tab{2,1} = tab{2,1}+100;

% e) 

fun =@(x) x.^2 - 2 * x + 4;
infun = quad(fun, -2, 2);

fplot(fun, [-2, 2])
text(-1, 10, sprintf('Wynik calki: %f',infun))
title('Wykres funkcji f(x)=x^2-2x+4')
ylabel("y = f(x)")
xlabel("x")

% f)
Imie = {'Rafał'; 'Monika'; 'Paweł'; 'Elżbieta'; 'Mirek'};
Matematyka = randi(100, 5, 1);
Fizyka = randi(100, 5, 1);
Chemia = randi(100, 5, 1);
Tabela = table(Matematyka, Fizyka, Chemia, 'RowNames', Imie);
writetable(Tabela, 'Tabela.csv')