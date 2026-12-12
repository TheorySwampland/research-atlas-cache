# 条件位置在横质心附近的幂上盖

Lacia。固定任一条实际磁切线 $X$，采用 02 [全自旋首项 (1)][uniform]、[预解横窗 (1)][profile]的主证、[单磁远横尾 (1)][far]和[内部质量型 (1)][mass]及所列的候选输入。这项上盖只用一次抽样，位置变量是内坐标 $x$，零即横质心。仍用 $p$ 表谱点的条件概率，$G(f)=p(f)$ 表乘子，$h_X(T)=\sqrt{K_X(1/T)/T}$。记 $L(r)=\mathbf1_{\Lambda\le r}$。$z_r$ 是**奇磁**首项在 $L(r)$ 上的向量代表，不是剪切波。

## 估计

存在固定 $\gamma>0$，对 $0<t\le1$，
$$
     \boxed{\begin{aligned}
          \langle z_1,\mu([-t,t])z_1\rangle&\le C t^\gamma,\\
          \langle z_r,\mu([-t r,t r])z_r\rangle
                            &\le C t^\gamma/h_X(1/r)^2
                                           \qquad(r>0).
     \end{aligned}}                                                 \tag{1}
$$
此处不需预先知道每份 $p$ 无原子。第二式直接由第一式换单位。

先取 $v=J_X[(1+M^2)^{-j}]$，固定 $j\ge2$，$E_v$ 为其未归一谱积分。记 $D=(1+M^2)^{1/2}$，$H=M^2$。取 $g(x)=x e^{-x^2}$，则 $g'(0)=1$ 且
$$
                  c\min(x^2,1)\le1-g'(x)\le C\min(x^2,1).
$$
令 $l_t'$ 是取值 $[0,1]$、支在 $[-2t,2t]$、在 $[-t,t]$ 恒一的光滑窗，$|l_t|\le4t$。用平方梯度
$\Gamma(G(g),G(l_t))=p(g'l_t')-p(g')p(l_t')$ 与质量型极化，得
$$
 \begin{aligned}
   E_v[p([-t,t])\,p(\min(x^2,1))]
      &\le c^{-1}E_v\Gamma(G(g),G(l_t))+C t^2,\\
    E_v\Gamma(G(g),G(l_t))&=\Re\langle HG(g)v,G(l_t)v\rangle
             -\Re\langle Hv,G(g)G(l_t)v\rangle\\
      &\lesssim_\epsilon t^{2/3-\epsilon}.
 \end{aligned}                                                       \tag{2}
$$
具体第一行可将 $\Gamma$ 的期望乘 $1/c$ 后加 $Ct^2$，即使协方差有负部也成立。固定 $1/3<r_0<1$，第一项按 $D^{-r_0},D^{r_0}$ 配对。02 预解横窗给前者有界，后者由
$\|G(l_t)v\|\lesssim t,\ \|D G(l_t)v\|\lesssim1$ 插值。后一个一次图界来自 $|\Gamma(G(l_t))|\le1$ 和 $Hv$ 普通有界。若先用紧支原函数，在无穷远截断并以梯度及普通范数的支配收敛即可。令 $r_0$ 略大于 $1/3$。

对于 $0<s\le1,\ W\ge1$，分出 $\Lambda\le s$，余下用
$$
            s^2\le p(x^2)\le
                 W^2p(\min(x^2,1))+p(x^2\mathbf1_{|x|>W}).
$$
第一份的 $\|L(s)v\|\lesssim1/h_X(1/s)$，由全自旋首项对质量带求和，超过 $1/s$ 用原波尾即可。远横尾稿给最后一项的期望至多 $C_\epsilon W^{-1+\epsilon}$。故
$$
   E_v p([-t,t])\le C_\epsilon
       \left(s^{2\delta_-}+s^{-2}W^2t^{2/3-\epsilon}
                            +s^{-2}W^{-1+\epsilon}\right).
                                                                    \tag{3}
$$
例如 $s=t^{1/32},W=t^{-1/8}$，得 $C t^\nu$，可取 $\nu=\delta_-/16$。

## 逼近首项

取 $0<u\le1$，$v_u=J_X[(1+M^2/u^2)^{-j}]$，令 $d_u=\langle\Phi_X,v_u\rangle\asymp h_X(u)^2$。全自旋首项给
$$
              \|L(1)v_u/d_u-z_1\|\le C u^\eta
                                                                    \tag{4}
$$
其中 $\eta>0$ 可缩小。将 $M\le u$ 作一带，其后 $M\asymp l\ge u$ 的误差至多 $C (u/l)^{2j} l^\eta h_X(l)^2$，$l>1$ 时直接用普通范数和首项常数上盖也成立。二幂求和给 (4)。

换到 $\sigma_{-\log u}X$，$v_u$ 对应 $h_X(u)$ 乘单位预解波，新位置是 $u x$。因 $\mu([-t,t])$ 为正收缩并与 $L(1)$ 对易，
$$
  \langle z_1,\mu([-t,t])z_1\rangle
     \le C u^{2\eta}+C\, (ut)^\nu/h_X(u)^2
     \le C\left(u^{2\eta}+t^\nu u^{-2\delta_+}\right).
$$
取 $u=t^{\nu/(2\eta+2\delta_+)}$，得到 (1)，例如 $\gamma=\eta\nu/(\eta+\delta_+)$。

## 磁质量测试

对 $w=J_X[f(M^2)]$，$f$ 为 Schwartz，定义复测度
$$
               d\mathfrak m_{X,f}(x)=c_X(\mu(dx)w).
$$
它逐真长度带定义，按总变差绝对可和，且
$$
 \boxed{\qquad
   |\mathfrak m_{X,f}|([-t,t])\le C\mathfrak p(f)t^{\gamma/2},
      \qquad
   |\mathfrak m_{X,f}|(\mathbb R)\le C\mathfrak p(f).
     \qquad}                                                       \tag{5}
$$
在 $\Lambda\le1$ 以 $z_1$ 实现。对任意模至多一且支在 $[-t,t]$ 的有界 Borel 函数，谱上 Cauchy 由 (1) 给上盖 $C t^{\gamma/2}\|w\|$。在 $R<\Lambda\le2R$、$R\ge1$ 二幂，改用 $z_{2R}$ 和 (1) 次行，右槽只付 $\|\mathbf1_{\Lambda>R}w\|\le C_N R^{-N}\mathfrak p_N(f)$，见[余弦支撑 (2)](../light/scalar.md)和逆变换光滑分片。由 $1/h_X(1/(2R))\lesssim R^{\delta_+}$ 求和得 (5)。特别这里不允许[扇区稿](sector.md)位置逆变换的原点项。单份条件概率的有无密度不能从 (5) 推出。

[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[far]: ../../20261211-ising-c4-02-entropy/pencil/feedback.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
