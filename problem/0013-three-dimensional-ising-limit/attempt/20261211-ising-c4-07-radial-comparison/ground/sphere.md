# 球面三方向的合并一次矩

本端 ising-c4-07，Lacia。采用[水平推进 (1)–(3)](horizontal.md)、[物理速度 (1)](current.md)、t16y [三方向 (1)–(4)](../../20261211-scale-rigidity/sphere/trace.md)及其候选前提。$B=D^* w D$，$w_y=1+|y|^2$，$v$ 是正取向单位首态，$G=Dv$。令 $\lambda$ 为对应谱底，点表示相对半径对数的导数。取

$$
 n(y)=\frac{(2y_1,2y_2,1-|y|^2)}{w_y},\quad
 f_i=D^*(w n_i G),\qquad b_i=f_i-\langle v,f_i\rangle v ,
$$

$i=1,2,3$。于是 $\langle v,f\rangle=(0,0,\dot\lambda)$。令 $H=B-\lambda$ 在常数、首态的正交补内取值。以下双标记积分的两端均在同一份面记录上。记

$$
   J=\int k |y-z|^2 G_y G_z\,d\nu,\qquad
   C=\int |y-z|^2 |c_v|^2\,d\nu ,
$$

$c_v$ 是[远环稿](annulus.md)所用的对称核。两者均有限。

## 两个正谱矩

有

$$
 \boxed{\begin{aligned}
    N&=\sum_i\|b_i\|^2=\lambda^2+4J-2C-\dot\lambda^2 ,\\
    M&=\sum_i\|H^{1/2}b_i\|^2\\
     &=\int w_y w_z k(y,z)(n(y)-n(z))
                    \cdot\big((D_y f)G_z-(D_z f)G_y\big)d\nu .
 \end{aligned}}                                                     \tag{1}
$$

第二行到第三行由[水平推进 (2)](horizontal.md)与[速度 (1)](current.md)合并。各项在取反对称差后绝对可积。第三方向有 $f_3=2Av-\lambda v$，故直接付物理速度的四倍。

说明首行，亦可对读 t16y [弦长稿 (1)](../../20261211-scale-rigidity/lacunary/chord.md)。对位置乘子 $m$ 有界 Lipschitz 时，取 $u=v$，由 t16v [投影 (1)、(3)](../../20261211-tangent-uniqueness/harnack/rotation/projection.md)所用的联合型分解，

$$
    \|L_m v\|^2+\tfrac12\int(m_y-m_z)^2 |c_v|^2d\nu
     =\int m^2 G D A v\,d\mu
               +\int k(m_y-m_z)^2 G_yG_zd\nu .                    \tag{2}
$$

确实 $\mathfrak h(mG)=\mathfrak h(m^2G,G)$ 加最后一个跳项，$K G=D A v$ 由[半阶 (1)](half.md)和梯度交织。又 $d(mG)=(m_y-m_z)c_v$。已知 $\sqrt w G$ 在标记型域和 $A v$ 在 $B$ 型域。可取 $m=y_i\chi_L(y)$ 再 $L\to\infty$。具体地，$m G$ 按标记型趋于 $y_i G$，因 $m/\sqrt w$ 及其斜率有共同上盖，由[有界乘法 (3)](../../20261211-tangent-uniqueness/harnack/rotation/axis.md)先在紧支联合型核上检验再逼近。故 $d(y_iG)=(y_i-z_i)c_v$ 二次可积。右侧第一项用 $w |G DAv|$ 支配。最后一项先用 Fatou 得含 $|y_i-z_i|^2$ 的有限上盖，合并两轴后再用 $C_0 |y-z|^2 k G_y G_z$ 支配，证明极限等号。

对两轴和 $m=1$ 求和，得

$$
        \|A v\|^2+\sum_{i=1}^2\|J_i v\|^2
                       =\lambda\langle A v,v\rangle+J-C/2 .
$$

代 $f_1,f_2,f_3$ 的值再扣 $\dot\lambda^2$，得 (1)。

## 直接检验单边关系

[三方向 (4)](../../20261211-scale-rigidity/sphere/trace.md)给出逆一次矩。在现有正一次矩下可直接使用

$$
  \boxed{\quad
     \sum_i\|H^{1/2}b_i-2H^{-1/2}b_i\|^2
               = M-4N+6\lambda+4\dot\lambda-2\ddot\lambda .
      \quad}                                                        \tag{3}
$$

因此只要在每条实际切线的轨道上，某个 $C_0,\delta_0>0$ 下满足

$$
    M-4(\lambda^2+4J-2C)+6\lambda+4\dot\lambda
       \le C_0|\dot\lambda|^2\log(2/|\dot\lambda|)
                         \qquad(-\delta_0\le\dot\lambda\le0),        \tag{4}
$$

零点右侧取零，则按[物理速度 (3)–(4)](current.md)同一发散积分及首次退出可得完整 C。因为 $4\dot\lambda^2$ 可由右侧调整常数吸收，常数谱轨道上 (3) 的平方和仍必须为零。反向伸缩不变时各平方均为零，(4) 成立。

相对于 t16y 的 $\mathcal S$，

$$
          \lambda\mathcal S
            =4(N+\dot\lambda^2)-M+
                 \sum_i\|(H-2)(H+\lambda)^{-1/2}b_i\|^2
                   +4\dot\lambda^2/\lambda .
$$

这只用 $\frac{(\lambda+2)^2}{x+\lambda}-\lambda=4-x+\frac{(x-2)^2}{x+\lambda}$。故直接使用 (4) 舍掉了一份非负余项，好处是右侧检验的 $M,N$ 都已写成双标记积分。此处尚未给 (4) 的符号。
