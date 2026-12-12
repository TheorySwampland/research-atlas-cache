# 剖面平移差的二幂总量只见弥散质量

**ising-05，Lacia，候选证明。** 在任一实际切线的源空间工作。用 02 [逐切线剖面 (1)](../../20261211-ising-c4-02-entropy/balance/ward.md)及本端[小片几何 (3)](../evolution/spot.md)。光线荷写成 $H_f=b\int f\,d\lambda$，$\lambda$ 是含横向质心的交换位置概率，记 $w_z=\lambda(\{z\})$ 及 $\lambda_0(dz)=\mathbf1_{\{w_z=0\}}\lambda(dz)$。真空上涉及 $b$ 的表达式取零。

## 上盖

$r$ 取二幂 $2^j$，$j\ge0$。选 $D,G>0$，实 Borel 剖面 $g$ 满足 $|g|\le G\mathbf1_{[-D,D]}$。取 $r_*(\delta)\to\infty$ 且 $\delta r_*(\delta)\to0$。固定实有界一致连续横窗 $\zeta$，$\psi\in\operatorname{Dom}\sqrt b$。写
$$
  h=\delta r,\qquad
  V_{\delta,r,y}=\exp\big(i H_{r\,g((\cdot-y)/h)}\big),\qquad
  \mathcal N_{\delta,R}(\zeta,\psi)=
   \sum_{R\le r\le r_*(\delta)}
      \frac1{\delta r^2}\int_{\mathbb R}\zeta(y)^2
                         \|(V_{\delta,r,y}-1)\psi\|^2dy .
$$
则对 $R\ge1$，
$$
 \boxed{\begin{aligned}
   \limsup_{\delta\downarrow0}\mathcal N_{\delta,R}(\zeta,\psi)
      &\le C DG
        \left\langle\psi,
          b\!\int\zeta(z)^2\min\left(1,\frac1{G R b w_z}\right)
                            \lambda(dz)\,\psi\right\rangle,\\
   \lim_{R\to\infty}\limsup_{\delta\downarrow0}
                    \mathcal N_{\delta,R}(\zeta,\psi)
      &\le C DG
        \left\langle\psi,b\!\int\zeta(z)^2\lambda_0(dz)\,\psi\right\rangle .
 \end{aligned}}                                                      \tag{1}
$$
在 $w_z=0$ 时最小值按一读。此处 $C$ 是数值常数，剖面可随 $\delta,r,y$ 可测变化，只需同一支撑与上界。因此也可将每个几何尺度容许在固定倍率内连续变化，按 $dr/r$ 积分或取其积分式的上确界。对上确界须先用下文的公共盒上盖。

### 证明

逐联合谱点。对 $I_{r,y}=[y-D\delta r,y+D\delta r]$ 置 $s=G r b\,\lambda(I_{r,y})$，则
$$
       |V_{\delta,r,y}-1|^2
             \le\min(4,s^2)\le 4s\,m(s),\qquad
             m(s)=\min(s,1/s),\quad m(0)=0 .
$$
将 $s$ 中的一份 $\lambda(I_{r,y})$ 换成积分 $\int\mathbf1_{I_{r,y}}(z)\lambda(dz)$，再作 $y=z+\delta r u$。第 $r$ 项至多
$$
  4 G b\int\lambda(dz)\int_{-D}^D
         \zeta(z+\delta r u)^2\,m(t_r(z,u))\,du,\qquad
  t_r=G r b\,\lambda([z+(u-D)\delta r,z+(u+D)\delta r]).
                                                                    \tag{2}
$$
每个这样的 $u$ 使区间随 $r$ 递增且总含 $z$。故 $t_{2r}\ge2t_r$，又 $t_r\ge G r b w_z$。在 $t_r\le1$ 的正值段从末项倒求和，超过一后从首项顺求和，得
$$
       \sum_{r\ge R} m(t_r)\le4\min(1,1/(GRb w_z)).
$$
若有零段，其贡献为零。由 $\delta r_*\to0$，将 $\zeta(z+\delta r u)^2$ 换成 $\zeta(z)^2$ 在总和后的误差至多为 $o(1)b$ 乘固定常数。按 $\psi$ 的谱测度积分即得 (1) 首式。再用支配收敛得次式。这里没有对弥散概率的小区间质量要求统一的幂次。

若 $r$ 只取一个固定值，再送 $\delta\to0$，(2) 中 $t_r\to G r b w_z$，故该一项的弥散贡献也消失。对允许随 $\delta$ 增大的二幂总和，不作此交换。

## 双楔向量的变化

取固定 $D_0>0$，令 $F_{\delta,r,y}$ 为有界收缩，局域在推进后的
$$
      |u|<D_0\delta^2 r,\quad |v|<D_0 r,\quad
                      |y'-y|<D_0\delta r .
$$
对真面乘法，此处原片是半宽 $D_0\delta r$ 的双侧方片。允许一般形状。令 $J\in M,C\in M'$ 有界，$M$ 是右楔。按[小片几何](../evolution/spot.md#在覆盖小片的楔外取同一族稠密向量)可在两侧各选常数 $L>0$ 及符合前节条件的固定剖面 $g_\pm$，使
$$
   U_\pm=e^{\mp i L\delta^2 r a}\exp(iH_{r\, g_\pm((\cdot-y)/h)}),
   \quad C^-=\operatorname{Ad}U_-(C),\quad
         J^+=\operatorname{Ad}U_+(J)
$$
满足 $C^-\in M',\ J^+\in M$，且两者各与 $F_{\delta,r,y}$ 及其伴随对易。具体 $g_+$ 取在中心固定大区间上恒 $2D_0+2$ 的非负光滑紧支剖面，$g_-=-g_+$，$L>2D_0+2$。

若 $\zeta$ 紧支且 $\psi\in\operatorname{Dom}a\cap\operatorname{Dom}\sqrt b$，(1) 的 $V$ 可换为上述 $U_\pm$。确实将差分解成酉乘原剖面差，加单独的 $u$ 平移差。后者在二次总量中至多花
$$
     C\|\zeta\|_2^2\|a\psi\|^2\delta^3(1+\log r_*)=o(1).
$$
对前者用整份加权二次范数的三角不等式即可。于是对 $w=C\Omega=J\Omega$ 具备上述图条件时，$d^-=(C-C^-)\Omega,\ d^+=(J-J^+)\Omega$ 满足
$$
 \boxed{\quad
  \lim_{R\to\infty}\limsup_{\delta\downarrow0}
    \sum_{R\le r\le r_*}\frac1{\delta r^2}\int \zeta(y)^2
       |\langle d^-,F_{\delta,r,y} d^+\rangle|\,dy
       \le C_{D_0}\left\langle w,
                  b\!\int\zeta(z)^2\lambda_0(dz)\,w\right\rangle .
       \quad}                                                       \tag{3}
$$
直接取 Cauchy 即证。固定 $D_0$ 时常数不依赖于 $w$ 的两份代表。

## 与真面条带的关系

若 $F=F_{\delta,r,y}$，则
$$
 \begin{aligned}
   \langle w,F w\rangle
    &=\langle d^-,F d^+\rangle
      +\langle\Omega,F(C^-)^* w\rangle
      +\langle w,J^+ F\Omega\rangle
      -\langle\Omega,F(C^-)^*J^+\Omega\rangle .                    \tag{4}
 \end{aligned}
$$
两枚代表移过 $F$ 即可。$F\Omega=F^*\Omega=0$ 时后三项消失，严格局域的有界元在真空分离性下此时本身为零。[真面能量](../sector/energy.md)杀真空，但含全局乘法势，不能直接用 (4) 的对易性。只把远处资料截掉时也需控制 (4) 的后三项。

一个足够的目标是对任意固定 $K$，取 $r_*=K\log(1/\delta)$，以 (3) 型的二次总量或有限和加消失误差上盖真面 $R\delta<|x|<K\delta\log(1/\delta)$ 内的 $\sqrt2\delta$ 倍能量，横窗同取 $\zeta^2$。若常数与 $w,\zeta$ 无关，则结合[原子下盖 (1)–(2)](../sector/operator.md)给矛盾。具体先由 $\mathcal D$ 的图稠密及总能量上盖延至所有固定带，再在 $1\le b\le2$ 的带上以 $w=b^{-1/2}\phi$ 读出条带上盖。令 $K$ 增大时若常数随 $K$ 变，只需逐个固定的 $K$ 先消去原子部分。确实上盖为常数乘 $\lambda_0(dy)$，在[带标记空间](../sector/operator.md#加一份读出点)上按横向阶梯函数逐块提升，故在 $w_y>0$ 的谱上为零。对 $K$ 单调取极限后仍为零。

本页尚未证明这一条带上盖。
