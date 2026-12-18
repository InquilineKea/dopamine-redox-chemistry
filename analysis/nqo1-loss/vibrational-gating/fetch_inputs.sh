#!/usr/bin/env bash
set -euo pipefail
mkdir -p cga sqa
c=https://raw.githubusercontent.com/InquilineKea/cga-dopamine-semiquinone-hat/a8898fb019d16f168f7512422622244997860ef9
s=https://raw.githubusercontent.com/InquilineKea/leukoaminochrome-hat-panel/663b1e25835c867295c9aed49dd865cc153e40f0
curl -fsSL "$c/data/dft_endpoint_restart/reactant_freq.hess" -o cga/reactant_freq.hess
curl -fsSL "$c/data/dft_saddle_final_freq.hess" -o cga/dft_saddle_final_freq.hess
for i in forward_F backward_B; do
 a=${i%_*}; b=${i#*_}
 curl -fsSL "$c/data/dft_irc_${a}_IRC_${b}_trj.xyz" -o cga/dft_irc_${a}_IRC_${b}_trj.xyz
done
for j in re ts; do curl -fsSL "$s/record/kie_hessians/ascorbate__sqa/r2_${j}_freq.hess" -o sqa/r2_${j}_freq.hess; done
sha256sum -c INPUT_SHA256SUMS
