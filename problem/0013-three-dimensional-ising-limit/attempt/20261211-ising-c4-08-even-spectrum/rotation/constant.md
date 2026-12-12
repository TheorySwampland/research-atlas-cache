# 移动带的常值列与整锥的标准部分

Lacia，ising-c2-08，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。在增广网上去真空，采用 t16v [移动带内函数 (1)–(6)][inner]、[输出一次族 (1)–(4)][pencil]、[磁零点 (1)–(5)][zero]、[标准项直线 (1)–(8)][cone]，02 [相邻角 (1)–(4)][angle]、[切口 (1)–(7)][slit] 及各自的候选输入。下文不要求标准项非零，不要求正质量谱有密度。

## 固定一行时的常值子空间

沿用 02 的编号 $\ell=-m\in\mathbb Z$，只取静止自旋零的单磁输入 $L^2(d\nu)$，$d\nu(M)=2\pi\,d\rho_X(M)$，$a=\sqrt{2M}$。写 $U_\ell(z)$ 为取该行后的上半面内函数，$\omega_\ell$ 为其零频率等距，$K_\ell(z)=1-U_\ell(z)^*U_\ell(z)$。则对任意 $z\in\mathbb C_+$，
$$
 \boxed{\begin{aligned}
    \ker K_\ell(z)&=\{f:U_\ell(w)f=\omega_\ell f\ \text{对所有 }w\in\mathbb C_+\}\\
       &=\mathbf1_{S_\ell}L^2(d\nu),\\
    S_\ell&\subset S_{\ell+\epsilon}\quad
            (\epsilon=\pm1,\ \epsilon\ell\ge0).
 \end{aligned}}                                                     \tag{1}
$$
集合均按 $\nu$ 零集取商。对每个 $\ell$ 分别有
$$
 \boxed{\quad
   \vartheta(M)=0\quad\text{于 }S_\ell\text{ 上 }\nu\text{ 几乎处处},
          \qquad \vartheta=J^*\Pi_-J=J^*\Pi_+J .
       \quad}                                                       \tag{2}
$$
这里 $J$ 是内部单磁嵌入，$\Pi_\pm$ 是整未来锥、整过去锥的标准直和项投影，$\vartheta$ 是 03 [磁质量的标准部分][current]中的乘子，两号相同用时间反射。特别若有整锥标准性，每一内点的缺口都单射。这里没有一致正下界。

### 由反对易式恢复质量谱投影

在一点取等的收缩全纯向量必为常值，由标量最大模原理即可，常值由零频率极限识别。02 相邻角 (1) 给测试型
$$
 \{a,K_\ell(z)-K_{\ell+\epsilon}(z)\}\ge0,\qquad
 K_\ell(z)\ge K_{\ell+\epsilon}(z)\ge0 ,
$$
测试取任意正紧质量带。沿半轴相加，用 02 切口 (1) 令远端趋零，得 $\{a,K_\ell(z)\}\ge0$。于是在同一质量带上对 $s\ge0$ 微分得到
$$
                      e^{-sa}K_\ell(z)e^{-sa}\le K_\ell(z).
                                                                    \tag{3}
$$
两侧有界，撤去质量截断。故 $\ker K_\ell(z)$ 在 $e^{-a}$ 下不变，随即约化其所有谱投影。单磁行质量单重，得到 (1)。这一步不能只用 $K_\ell(z)$ 的正性。

### 向中心行返回

先沿 $\ell\ge0$ 向外。设 $f$ 支于 $S_{\ell+1}$ 与正紧质量段的交。按 [一次交织][pencil]，
$$
   C_-(z)\omega_{\ell+1}f=U_\ell(z)(z+ia)f,\qquad
   C_-(0)\omega_{\ell+1}f=i\omega_\ell af,\qquad
   C_-(z)=C_-(0)+z D_- .
$$
写 $z=iy$，$y>0$。由内函数收缩，
$$
         \|\omega_\ell a f+y D_-\omega_{\ell+1} f\|
                                  \le \|(a+y) f\| .
$$
更强的是实边取等。对几乎处处实 $r$，
$$
    \|i\omega_\ell af+rD_-\omega_{\ell+1}f\|^2
                                =\| (r+ia)f\|^2 .
$$
比较 $r^2$ 系数得到 $\|D_-\omega_{\ell+1}f\|=\|f\|$，故列在 $|D|=1$ 上。还须识别这个向量的方向。对所有 $z\in\mathbb C_+$，
$$
    U_\ell(z) f = D_-\omega_{\ell+1} f
                 +i(\omega_\ell-D_-\omega_{\ell+1})a(z+ia)^{-1} f .
                                                                    \tag{4}
$$
仅比较实边范数不能保证右端恒定。例如标量 Blaschke 因子也有相同实边模。进一步用反向移行
$$
     C_+(z)U_\ell(z)f=\omega_{\ell+1}(z-ia)f .
$$
这两式允许 (4) 中的内因子。以下判别对每条半轴只使用 (1)，不以反向取等为前提。

## 用一条有号质量直线反测

取 $f\in\ker K_\ell(z)$。设 $L_n$ 为 [标准项直线 (2)][cone] 的上半面收缩内函数。对任意紧支于 $\{\alpha_n>0\}$ 的二次测试 $h$，
$$
          \langle\omega_\ell f,L_n(w)h\rangle=0
                              \qquad(w\in\mathbb C_+).              \tag{5}
$$
确实实频率 $r$ 充分负时，$m=-r\alpha_n-|\alpha|^2/2>0$ 在该支撑成立。此时 $L_n(r)h$ 落在 $G=\sqrt{E+M}$ 的负号支，和 $U_\ell(r)f$ 所在的 $F=\sqrt{E-M}$ 支正交。由边界唯一性即得 (5)，随后可撤测试支撑。

在 $r>0$ 的 $F$ 支上，$M=r\alpha_n+|\alpha|^2/2$，$q=rn+\alpha$。只取 $n=(1,0)$。由 [直线 (5)–(8)][cone] 和 [内函数 (2)][inner]，$L_n(r)^*U_\ell(r) f$ 的点值模是 $\|\psi_f(M)\|$，其中
$$
        \psi_f(M)=\mathbf1_{M>0}(\mathcal B Jf)(-M),
           \qquad
        \|\psi_f(M)\|^2 dM=|f(M)|^2\vartheta(M)\,d\rho_X(M).
$$
角相位和 $T(r)$ 都是模一。$q$ 的测度为 $d^2q=dM\,d\varphi$，$\alpha_n>0$ 即 $q_n>r$。对每个 $M>0$，在 $|q|=\sqrt{r^2+2M}$ 上这段弧有正角度。因此由 (5) 得 $\vartheta f=0$，即逐行的 (2)。

## 使用边界

是否所有 $S_\ell$ 都相同还需处理 (4) 中的内因子。另见[正频损失](delay.md)的定量下盖。此处没有从常值列推断另一支全部消失，也没有把标准直和项的投影换成全空间恒等。

[inner]: ../../20261211-tangent-uniqueness/shell/arrival/inner.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[zero]: ../../20261211-tangent-uniqueness/shell/stationary/arrival-zero.md
[cone]: ../../20261211-tangent-uniqueness/shell/arrival/cone.md
[angle]: ../../20261211-ising-c4-02-entropy/border/angle.md
[slit]: ../../20261211-ising-c4-02-entropy/border/slit.md
[current]: ../../20261211-ising-c4-03-even-channel/support/current.md#磁质量的标准部分
