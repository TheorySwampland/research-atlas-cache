# 零质量射线各角行上的推进速度

逐枚实际切线，采用[角行 (1)–(4)](mode.md)及[速度下盖](speed.md)所用的 02 与 12 候选输入。仍需每个门槛各有一份时间轴有限宽。以下在固定总次数 $j$ 比较**相邻角行**，与[高阶平均](speed.md)中改变总次数的动量降阶不同。令 $D_+=D_1+iD_2$，$D^2=|D|^2$，$t=\log Z$。按[角行稿](mode.md)的普通角 $e^{im\phi}$ 约定，$D_+$ 把 $m$ 送至 $m+1$。

## 固定角频的结论

<!-- dag
id: mirror-angular-shift
claim: 逐门槛时间轴宽假设下，固定总次数 j，对零质量射线的相邻角行，推进速度复分量 D_+ 按归一化系数给出渐近移位。对任一固定角频，移位平方误差、1−|D|² 与 1−4V₀ 的有权谱量在任一紧对数带为 O(j 的 3δ−1 次幂)，全角行求和为 O(j 的 3δ 次幂)。不依赖尺度律或不变平均。
use: [mirror-angular-mode, mirror-angular-speed, ../../20261211-ising-c4-02-entropy/front/velocity.md#链式与强极限]
-->

省略固定的 $j$，置 $p=p_j=2(a+2j)$，$C_m=C_{j,m}$，$B_m=B_{j,m}$，$N_m=N_{j,m}$。在正紧谱带上读 $C_m$，即用任一更高门槛的 Riesz 向量再投影。定义
$$
     a_m(t)=\frac{N_m(e^t)}{B_m e^{pt}},\qquad
     u_m=\frac{\phi(t)^{1/2}e^{-pt/2}}{\sqrt{p B_m}} C_m,\qquad
     A_m=\int\phi(t)a_m(t)\,dt ,
$$
其中 $\phi$ 是任意固定非负非零实光滑紧支函数。则
$$
       \|u_m\|^2=A_m+O_\phi(j^{3\delta-1}),\qquad
        c_\phi\le A_m\le C_\phi j^{3\delta},\qquad j\ge1,            \tag{1}
$$
在全体 $|m|\le j$ 上一致。由[角行稿 (1)](mode.md)分部即可。

对 $-j\le m<j$ 置
$$
        L_m=\|u_m\|^2+\|u_{m+1}\|^2-
                              2\Re\langle u_{m+1},D_+u_m\rangle .
$$
则
$$
 \boxed{\begin{gathered}
       0\le L_m\le C_\phi j^{3\delta}
                               (j^{-1}+m^2/j^2),\qquad
       \sum_{m=-j}^{j-1} L_m\le C_\phi j^{3\delta},\\
       \|D_+u_m-u_{m+1}\|^2+\langle 1-D^2\rangle_{u_m}=L_m .
 \end{gathered}}                                                     \tag{2}
$$
倒向移位配 $D_+^*$ 和 $u_{m+1}$ 亦有末式，$\langle A\rangle_u=\langle u,Au\rangle$。因此对每个固定 $m$，推进速度模的偏差按真实谱量归一后是 $O_\phi(j^{3\delta-1})$，总次数**不再取平均**。由 12 [定向比较 (1)][compare]，$1-4V_0,\ |D-4\mathbf V|,\ 4\sqrt{V_0^2-|\mathbf V|^2}$ 均至多 $C(1-D^2)$，同样成立。这些上盖没有推出任何固定低阶上偏差为零。

## 反厄米性给出的精确配对

令 $U_s=e^{isK_1}$，取
$U_s(E-p_1)U_s^*=e^s(E-p_1)$ 的方向。对实 $\theta$ 写
$C(\theta)=\sum_m e^{-im\theta} C_m$。若
$$
      h_s=\cosh s-\sinh s\cos\theta,\quad
      \cos\theta_s=(\cosh s\cos\theta-\sinh s)/h_s,\quad
      \sin\theta_s=\sin\theta/h_s ,
$$
则
$$
        U_{-s} C(\theta)= h_s^j C(\theta_s).                         \tag{3}
$$
这是在有余量的共同有限带上读。单磁列被 Lorentz 群保持，零质量方向动量的能量乘 $h_s$，方向按上式变。由[角行稿](mode.md)和[角矩 (7)][turn]可在实体速度盘内部逐阶读变换，在每一固定阶按连续性到圆边。推进将任一固定带送到固定稍宽的带，小参数时可共用该带。因此 (3) 在任一紧带上不仅弱成立，预先在两侧取足够大的截断后再投到该紧带也成立。

取 $L=iK_1$，$\partial_s\theta_s|_0=\sin\theta$。按 Fourier 行有
$$
         L C_m=\tfrac12(j+m+1)C_{m+1}
                            +\tfrac12(j-m+1)C_{m-1},
$$
越界向量取零。对实光滑紧支 $f(t)$，
$$
       L(f C_m)= f L C_m+\tfrac12 f'(t)D_1 C_m .                    \tag{4}
$$
为避免未截断的生成元定义域问题，将 $U_s f C_m$ 写成
$(U_s f U_s^*) U_s C_m$，前因子只读稍宽带。由 (3) 可在那里对后因子强微分，前因子用 02 [有界链式][velocity]强微分。因此 $f C_m$ 属于生成元域，得 (4)。

记 $dG_m$ 为 $C_{m+1}$ 对 $D_+ C_m$ 在 $t$ 上的交叉谱量。旋转协变给 $D_1$ 在这两行间的交叉量是 $dG_m/2$。在 $f C_{m+1}, f C_m$ 上用 $L$ 的反厄米性，代 (4)，得
$$
       \int (f^2)'\,dG_m
           =-2\int f^2\big((j+m+1)dN_{m+1}+(j-m)dN_m\big),
$$
其中 $N_m$ 在 $e^t$ 处读。平方测试可极化。故
$$
       dG_m=2\left[(j+m+1)N_{m+1}(e^t)+(j-m)N_m(e^t)\right]dt .     \tag{5}
$$
可能的常数密度在 $t\to-\infty$ 消失，因为 $N_m(e^t)\to0$，且 $dG_m$ 的负端总变差由两枚平方谱量控制，亦趋零。最终
$$
 \boxed{\quad
        \langle u_{m+1},D_+ u_m\rangle
           =\frac{(j+m+1)A_m+(j-m)A_{m+1}}{2j+a}.
         \quad}                                                     \tag{6}
$$
这里用 $\sqrt{B_{m+1}/B_m}=(j-m)/(j+m+1)$，故 (5) 的两权在归一化后交换。

## 全角求和和内行

$D_+^*D_+=D_+D_+^*=D^2\le1$，从而 (2) 的末式及其倒向式成立。由 (1)、(6) 得
$$
       L_m=\frac{(a-1)(A_m+A_{m+1})
                         +(2m+1)(A_{m+1}-A_m)}{2j+a}
                             +O_\phi(j^{3\delta-1}).
$$
全角求和时，第二项的分子之和是
$(2j-1)(A_{-j}+A_j)-2\sum_{-j<m<j}A_m$，得 (2) 的求和界。对单行，
$$
        |A_{m+1}-A_m|\le C_\phi
               \left(j^{3\delta/2}\sqrt{L_m}+j^{3\delta-1}\right)
$$
因为 $L_m\ge(\|u_{m+1}\|-\|u_m\|)^2$。代回，用平方配方吸收一半 $L_m$ 即得所列上盖。特别地，固定角频上的归一化质量有共同正下盖，用到 $3\delta<1$。

[turn]: ../traceprobe/turn.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[compare]: ../../20261212-ising-12-scale-flow/combination.md
