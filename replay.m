% Regenerate the Kp column of Table 2 (Optimized PI controller) of PMC8516987.
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects).

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
rand(905, 1);                 % 905 draws consumed before row 1 of the table
Kp = 20 * rand(30, 1);        % "Optimized PI controller", Kp, points 1-30

% published Kp as printed text (keeps trailing zeros, e.g. 5.8830)
fid = fopen('table2.csv', 'r');
fgetl(fid);                   % header
pub = cell(30, 1);
for i = 1:30
  f = strsplit(fgetl(fid), ',');
  pub{i} = f{6};
end
fclose(fid);

not_claimed = [3 27];         % published value differs from 20*u beyond rounding (see README)
ok = 0; n = 0;
for i = 1:30
  p = str2double(pub{i});
  dec = length(pub{i}) - find(pub{i} == '.');
  step = 10^(-dec);
  if i <= 19
    same = abs(p - Kp(i)) <= step / 2 + 1e-9;           % printed = round(20*u, dec)
  else
    same = (Kp(i) - p) >= -1e-9 && (Kp(i) - p) < step + 1e-9;   % printed = floor(20*u, dec)
  end
  if any(i == not_claimed)
    printf('row %d: published %s, generated %.6f (not claimed)\n', i, pub{i}, Kp(i));
  else
    n = n + 1; ok = ok + same;
  end
end
printf('%d of %d claimed Kp cells reproduced in MATLAB/Octave (rows 3 and 27 listed separately).\n', ok, n);
