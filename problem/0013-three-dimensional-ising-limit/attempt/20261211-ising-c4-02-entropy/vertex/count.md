# 两端的低谱在任意指定幂次下只需有限个方向

Lacia，ising-max-02。每条题定模型的实际磁切线，三维最近邻单位耦合、精确临界、零场无限体积自由态。采用 03 [物理双轴紧性 (1)–(3)][physical]、[内部紧性 (1)–(2)][internal]（Git blob 77cbbc565d57、fdfa5d01d332），t16y [平方根传播 (1)–(5)][tube]（ab9995ea6dbc）和[真长度的单位传播](../critical/radial.md)及各自候选前提。体积计数的灵感来自 t16w [欧氏球内插入 (1)–(3)][volume]（a1595c106f09）。下文直接数真实谱投影，未假定某份内部波有欧氏随机变量代表。

## 两种选择

令 $D\ge0$ 自伴，$L_r$ 为递增右连续的闭子空间投影，$r>0$。用以下任一组数据。

* 物理空间去掉真空，$D=\sqrt E$，$E$ 为时间能量，$L_r=\mathbf1_{\sqrt P\le r}$ 为全部方向抛物线荷平方根的共同上端。使用[全角稿](../front/hankel.md)的单位，此时 $a+b=E,\ 4ab=M^2+k^2$。也允许把 $L_r$ 换成任意预先给定相异两轴的对应真交。
* 正质量内部空间，$D=M$。固定整数 $j\ge0$，$L_r=\mathbf1_{\Lambda\le r}\wedge\mathbf1_{|S|\le j}$。这里 $S$ 是带号静止自旋。交不能换成两个投影相乘。

记 $E_u^D=\mathbf1_{D\le u}$，$s_n$ 是复奇异值（从一开始），则对任意 $p>0$ 有一个有限整数 $N_p$，使
$$
   \boxed{\qquad
         s_{N_p+1}(E_u^D L_r)\le C_p(ur)^p
                    \qquad (0<ur\le1).
        \qquad}                                                      \tag{1}
$$
$N_p,C_p$ 可对全体实际切线共用，内部的允许依赖 $j$，两轴版可依赖方向。物理版没有截静止自旋或普通角。(1) 未要求奇异方向在不同半径相等。

称 $w$ 是一枚点源，若它属于某个以 $\|(1+D)^{-l}\cdot\|$ 完备的负阶空间，且有普通向量列 $w_i\in L_{r_i}\mathcal H,\ r_i\downarrow0$，在某个固定有限负阶范数中趋于 $w$。等价地，对每个偶 Schwartz 窗 $f$，$\operatorname{supp}\widehat f\subset[-t,t]$，有
$$
                     f(D)w\in L_{c t}\mathcal H                         \tag{2}
$$
其中 $c$ 是余弦传播常数，物理版为 $1/2$，内部为一。事实上 $f(D)$ 把负阶收敛换成普通收敛，先用 $L_{r_i+c t}$ 再用右连续。反向用 $f(\epsilon D)$，$f(0)=1$。因此用任意一个更大的常数代替 (2) 中 $c$ 得到同一类源。

对 $\sigma\ge0$，记 $\mathcal Z_\sigma$ 为满足
$\|E_u^D w\|\le C_w(1+u)^\sigma$ 的点源。则取任意 $p>\sigma$，
$$
 \boxed{\qquad
                \dim_{\mathbb C}\mathcal Z_\sigma\le N_p .
       \qquad}                                                       \tag{3}
$$
常数 $C_w$、逼近阶数及选择的逼近列均可逐源改变。两轴版源和全方向版源是同一个空间，由 12 [三角式 (1)–(2)][triangle]（92f6dcacaf49）的上端包含直接得出。如果 $w$ 仅为质量一阶图反对偶且消去一切正长度紧带内的一阶图测试，兼具 $|S|\le j$，即为这里内部的点源，$\sigma=1$ 足够。用 (2)，将乘子移到超过 $t$ 的有限长度带测试上，余弦运算后得到正长度紧带内的一阶图波即可。

## 每一倍频程

在每组数据内，$\cos(sD)$ 把 $L_r$ 的像送到 $L_{r+c|s|}$ 的像。内部的 $\cos(s M)$ 保静止自旋带。每个定值 $U<\infty$，
$$
            E^D_{U/r} L_r
$$
在任意固定精度有统一有限秩逼近。对物理版直接由 03，伸缩换单位同时把两个谱门槛变到 $r=1$ 的问题。内部在单位带上先左乘在 $[0,U]$ 为一的光滑偶质量窗 $g$，紧支。$g(M)L_1$ 的像有共同质量、自旋上界和共同正阶长度矩，因输入长度有界，余弦传播从 $\widehat g$ 给出任意阶长度尾。按 03 内部紧性 (2) 即有统一有限秩。再左乘 $E^D_U$。此处只用每条切线内部的数目一致，不需要把不同切线的低谱投影逐项对齐。

取偶 Schwartz 窗 $\chi$，$\chi(0)=1,\ |\chi|\le1$，Fourier 支撑半径至多 $1/c$。可用实偶光滑紧支概率的 Fourier 变换。则
$$
       T_r=\chi(rD):L_r\mathcal H\to L_{2r}\mathcal H
$$
收缩且紧，在任意固定精度有统一近似秩，先截 $rD\le U$ 再用 $\chi$ 快降即可。选 $n$ 充分大，使在所有 $r$ 和所有切线上
$$
        \|\wedge^n T_r\|^{1/n}
               =\left(\prod_{i=1}^n s_i(T_r)\right)^{1/n}\le2^{-p}.
$$
例如取精度 $2^{-2p}$ 的近似秩，再取大于其两倍的 $n$。令 $T^{(k)}=T_{2^{k-1}r}\cdots T_r$，则 $s_n(T^{(k)})\le 2^{-kp}$，由外幂乘积上界。选固定小 $a>0$，当 $2^k r u\le a$ 时，$\prod_{i=0}^{k-1}\chi(2^i rD)$ 在 $D\le u$ 上有共同正下盖，因 $1-\chi(x)=O(x^2)$。这个乘积在 $L_r$ 上正好是 $T^{(k)}$。故
$$
       s_n(E_u^D L_r)\le C\,2^{-kp}.
$$
取最大允许的整数 $k$，$ru>a$ 用平凡界，得 (1) 的 $N_p=n-1$。

## 为何是整个源空间的维数

若 $N_p+1$ 枚源线性无关，取其张成 $V$。有一枚有限 $u$ 使 $E_u^D$ 在 $V$ 上单射，只须令递减的核在有限维内稳定。在 $V$ 中以 $\|E_u^D w\|$ 为范数，对 $w_r=\chi(rD/c)w$ 有
$$
         \|w_r\|\le C_V r^{-\sigma}\|E_u^D w\|,\qquad
         \|E_u^D w_r\|\ge\tfrac12\|E_u^D w\| .
$$
若 $c=1/2$，为使这一取窗确实落在 $L_r$ 中，这里取 $\chi$ 的 Fourier 支撑半径不超过一（前段的 $\chi$ 亦可作此选择）。第一式在 $D\le1/r$ 合并使用增长界，余下二幂求和，第二式对小 $r$ 显然。故 $s_{N_p+1}(E_u^D L_r)\ge c_V r^\sigma$，与 (1) 冲突。无须为整个源空间预设一个共同的谱上盖常数。

[physical]: ../../20261211-ising-c4-03-even-channel/wing/band.md
[internal]: ../../20261211-ising-c4-03-even-channel/wing/internal.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[volume]: ../../20261211-conformal-locality/local/number.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
