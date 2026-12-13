# 指数小真空腿的可见谱

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限自由态 Ising 任一实际磁切线的增广网。采用 08 [切口 (1)][cut]、[剖面 (1)–(2)][profile]、[楔与局域网][net]及其候选前提。动机是 t16w [磁探测器 (1)–(6)][row]（6b671487），下列模估计不要求零面上的点型。

## 真空与正效应

设 $\Omega$ 为 $M$ 的循环分离单位向量，$\Delta$ 为模算子。取 $0\le E\le1$ 属 $M$，$T,\ell>0$，$B\in M$，任意向量 $\psi$，记
$$
           P=\mathbf1_{\{-\log\Delta> 2\pi T\ell\}} .
$$
则
$$
 \boxed{\quad
 \|E^{1/2}\psi\|
  \le \|P\psi\| + 2\|\psi-B\Omega\|
       +\big(e^{\pi T\ell}\|B\|\|B\Omega\|\sqrt{\omega(E)}\big)^{1/2}.
 \quad}                                                             \tag{1}
$$
确实 $\|\Delta^{1/2} E B\Omega\|=\|B^*E\Omega\|\le\|B\|\sqrt{\omega(E)}$。在 $\langle B\Omega,E B\Omega\rangle$ 的第一槽插入 $P+(1-P)$。第一项至多 $\|PB\Omega\|\|E^{1/2}B\Omega\|$，第二项至多根号内的量。解一元二次不等式再用三角不等式即得。这里没有相对熵的均值损失。

## 移动切口

在保持 $a$ 的标架，$a,b$ 配 $u,v$，$2ab=M^2+k^2$，$H_\theta=a\rho(\theta)$，$\rho$ 含横质心。记 $\mathcal B$ 为原平楔的推进生成元，$U_s=e^{is\mathcal B}$ 满足 $U_s a U_s^*=e^s a$，$U_s b U_s^*=e^{-s}b$。本页记号把所引剖面稿的两光向坐标互换。取 $0\le\theta\le1$ 光滑，$\theta$ 在一段内等于一。$T>0,\ l\ge0,\ d\ge0$，令
$$
  \begin{split}
    W&=\operatorname{int}\{v<d,\quad
              u+(y-z)^2/(2(d-v))\ge -T\theta(z)-l\ \ (\forall z)\},\\
    M&=\mathcal M(W),\qquad L=-(2\pi T)^{-1}\log\Delta_M .
  \end{split}
$$
$M$ 包含平楔 $\{v<0,\ u>0\}$ 的代数。精确公式为
$$
      e^{itL}=e^{idb}
            e^{iT(e^{t/T}-1)(H_\theta+(l/T)a)}
                     U_{t/T}e^{-idb}.                              \tag{2}
$$
这是直接代入剖面 $-T\theta-l$ 再沿 $v$ 平移。特别地当 $T\to\infty,\ d,l/T\to0$，$L$ 的谱在固定向量上弱趋于 $H_\theta$ 的谱。对变动切线上的强列，只要推进、平移和有界光荷按[强传递][transfer]传递，结论照用。此处用酉矩阵元在每个固定 $t$ 的极限及零点连续性。

## 定量版

记 $\widetilde L=e^{-idb}Le^{idb}$。对 $a\le C$ 且在 $\mathcal B$ 域的 $\psi$，$\chi\in C_c^\infty(\mathbb R)$，
$$
 \begin{aligned}
  \|[\chi(\widetilde L)-\chi(H_\theta)]\psi\|
     &\le C_{\chi,C} T^{-1}\big(\|\mathcal B\psi\|+(1+l)\|\psi\|\big),
                                                             && T\ge1,\\
  \|\chi(L)e^{idb}\psi-e^{idb}\chi(H_\theta)\psi\|
     &\le C_{\chi,C} T^{-1}\big(\|\mathcal B\psi\|+(1+l)\|\psi\|\big).
 \end{aligned}                                                      \tag{3}
$$
在 (2) 中先去 $U_{t/T}$，费用 $|t|\|\mathcal B\psi\|/T$；$|t|\le T$ 的指数误差至多 $C(t^2+l|t|)\|\psi\|/T$，因为 $H_\theta$ 与 $a$ 强对易且 $0\le H_\theta\le a$。积分 $\chi$ 的 Fourier 逆核，在 $|t|>T$ 直接用二即可。

实际使用 (3) 时，若 $\psi$ 可由 $B\Omega$ 在 $e^{-idb}Me^{idb}$ 中以费用 $e^{o(T)}$ 逼近，则 $\chi(L)e^{idb}\psi$ 可在 $M$ 中以同级费用及至多 $\|\chi\|_\infty$ 倍误差逼近。先平移 $B$，再用 (2) 左端共轭、按 $\chi$ 的 Fourier 逆核弱积分；代数保持，真空不变。近似后的波位于 $\operatorname{supp}\chi$ 的 $L$ 谱内。故支撑取在 $\ell$ 以下时，(1) 的第一项精确为零。这样可以只在入射端付 (3) 的普通误差，无需提高 $H_\theta$ 对 $b$ 的保图阶数。

[cut]: ../../20261211-ising-c4-08-even-spectrum/cut.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[net]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[row]: ../../20261211-conformal-locality/beam/row.md
[transfer]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
