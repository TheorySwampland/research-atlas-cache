# 两个有限光向宽度的整体 Laplace 变换

本端 ising-c4-07，Lacia。采用[倒走稿 (1)–(5)](backward.md)、[光向矩 (1)](pulse.md)及各自候选前提。记号沿用前两稿，特别 $h=\sqrt{1+\operatorname{sech}^2s}-1$，$\theta=\tanh s$，$V_s=e^{\theta P}G_s$，$C_\pm=A\pm P$。

## 结论

对任意实 $\mu,\nu>0$，令
$$
    F_{\mu,\nu}(s)=
       \exp\!\left[-\tfrac h2(\mu C_++\nu C_-)\right]\xi(0),
             \qquad W_{\mu,\nu}(s)=V_s^*F_{\mu,\nu}(s).
$$
则
$$
 \boxed{\qquad
      W_{\mu,\nu}(s)\ \longrightarrow\
                   \left(\frac{1+\mu}{2}\right)^{-B/2} M .
       \qquad}                                                      \tag{1}
$$
极限与 $\nu$ 无关。对每个 $\tau\ge0$，在 $\mu>e^{2\tau}-1,\ \nu>0$ 的任意紧段积上，(1) 在 $e^{\tau B}$ 的图中一致成立，误差至多 $C e^{-(3/2-2\beta)s}$，对 $\mu,\nu$ 的任意固定阶数微分后也成立。$M$ 为[带边稿](horizon.md)的同一二次向量。这里两个宽度的比值不随 $s$ 无界增长，未作光面长度的远端推断。

## 保留一段倒走时间

固定 $\tau\ge0$ 和上述紧段积，可将 $\nu$ 区间扩大至包含一。取足够小的 $a>0$，使 $e^{2(\tau+2a)}-1<\min\mu$。如[倒走稿](backward.md)，
$$
 \begin{gathered}
   \rho=\tanh(s-\tau-a),\quad
   \zeta=\tanh(s-\tau-2a),\quad d=\theta-\zeta,\quad
   \delta=1-\theta^2,\\
   U=G_{s-\tau}F,\qquad H=e^{\rho p}U,\qquad Z=e^{\zeta P}U,\qquad
   \psi=e^{dP} F_{\mu,\nu}(s),
 \end{gathered}
$$
其中 $F$ 为任意单位二次向量。令 $W^\tau$ 为
$\langle W^\tau,F\rangle=\langle\psi,Z\rangle$ 的代表，参数 $(s,\mu,\nu)$ 略去。则 $G_\tau W^\tau=W_{\mu,\nu}(s)$，即 $W^\tau=e^{\tau B}W_{\mu,\nu}(s)$。因为 $\mu-d/h,\nu+d/h$ 均留在 $(0,\infty)$ 的固定紧段，
$$
         \|\psi\|+h\|A\psi\|\le C g(h),
      \qquad J\psi=i\left[\tfrac h2(\mu C_+-\nu C_-)-d A\right]\psi .
$$
后式由正高度磁点的刚体平移式，如[倒走稿 (5) 后](backward.md)。$\psi$ 在 $h$ 的单位上是固定正高度区间内、虚平移与高度的比值在 $(-1,1)$ 的固定紧段内的磁波。任意固定次参数导数再乘相应固定多项式。故[倒走稿 (3)–(4)](backward.md)的磁槽估计原样成立，包括参数微分。这里用的 05 尾估计和角协变导数所需的实时间 Schwartz 代价均一致，因在物理谱锥上保留固定的指数余量。

## 对数时间和两个宽度

定义 $D_0=\partial_s+4(\nu-1)\partial_\nu$。用[倒走稿 (5)](backward.md)的同一配对微分，在几乎处处时间有
$$
 \begin{aligned}
   \partial_s\langle W^\tau,F\rangle
     &=-Q(\psi,Z)+\langle (a_+ C_++a_- C_-)\psi,Z\rangle,\\
   a_+&=-d^2/2-\mu(\zeta h+h'/2),\\
   a_-&=-\delta-d^2/2+\nu(\zeta h-h'/2).
 \end{aligned}                                                       \tag{2}
$$
确实 $\psi'=[d' P-h'(\mu C_++\nu C_-)/2]\psi$，将 $B$ 从第二槽移回的配对贡献为
$$
       -Q(\psi,Z)-(\delta+d^2)\langle A\psi,Z\rangle
            -\zeta h\langle(\mu C_+-\nu C_-)\psi,Z\rangle .
$$
两份 $P$ 系数 $d'+\zeta'=\delta$，故得 (2)。因 $h'=-2h+O(h^2)$，有 $a_+=O(h^2)$、$a_-=2h(\nu-1)+O(h^2)$。于是 $\partial_\nu\psi=-(h/2)C_-\psi$ 消去后一个主项。

另取 $F\in\operatorname{Dom} B$，在第二槽将 $F$ 换成 $B F$ 而不作时间微分，得
$$
 \begin{aligned}
   \langle W^\tau,B F\rangle
       &= Q(\psi,Z)+(\delta+d^2)\langle A\psi,Z\rangle
               +\zeta h\langle(\mu C_+-\nu C_-)\psi,Z\rangle .
 \end{aligned}
$$
这里 $C_\pm$ 的系数分别为 $h(1+\mu)+O(h^2)$ 和 $h(1-\nu)+O(h^2)$。记 $\kappa=3/2-2\beta>0$，由上述公式、[倒走稿 (2)–(4)](backward.md)的单位时间积分，
$$
 \boxed{\begin{aligned}
  \int_S^{S+1}\!\sup_{\mu,\nu} |D_0\langle W^\tau,F\rangle|\,ds
       &\le C e^{-\kappa S},\\
  \int_S^{S+1}\!\sup_{\mu,\nu}
    \left|\langle W^\tau,BF\rangle
            +\langle(2(1+\mu)\partial_\mu-2(\nu-1)\partial_\nu) W^\tau,F\rangle
                    \right|\,ds
       &\le C e^{-\kappa S}.
 \end{aligned}}                                                     \tag{3}
$$
上确界只在已选的参数段积取。上盖对单位 $F$ 一致，第二行限 $B$ 图域的单位向量。任意固定次 $\mu,\nu$ 导数作用于这两份**整误差**后仍有同一上盖。确实倒走稿 (4) 中的热流槽 $H$ 与 $\mu,\nu$ 无关，另一槽只用所述一致的角权估计。故这里可在积分内取参数上确界，未将 $F$ 上确界带入积分。

## 特征线和识别

令 $\nu=1$，(3) 首行按单位段求和并取 $\|F\|\le1$ 的上确界，即得 $W^\tau(s,\mu,1)$ 趋于某个 $W^\tau_\infty(\mu)$，在任意固定阶 $\mu$ 导数下均有 $O(e^{-\kappa s})$ 的强误差。给定一般 $\nu$，沿 $t\le s$ 取 $\nu_t=1+(\nu-1)e^{-4(s-t)}$。以 $\langle W^\tau,F\rangle$ 的特征线积分减去常宽 $\nu=1$ 的特征线积分。固定早端 $t=t_0$ 的配对差为 $O(e^{-4(s-t_0)})$，其余按 (3) 首行的 $\nu$ 导数上盖，在 $[j,j+1]$ 上付 $C e^{-4(s-j-1)} e^{-\kappa j}$，可和。这也证明所有至少含一次 $\nu$ 微分的配对为 $O(e^{-\kappa s})$，因对特征线积分求该导数时有同一份指数因子。再按单位向量 $F$ 取上确界，即得所述全部强极限。

先用 $\tau=0$。在 (3) 第二行取 $\nu=1$ 后取晚段极限，得到
$$
   \langle W^0_\infty(\mu),B F\rangle
              +2(1+\mu)\langle\partial_\mu W^0_\infty(\mu),F\rangle=0
                    \qquad(F\in\operatorname{Dom} B).
$$
故 $W^0_\infty$ 有 $B$ 算子图，且解上述常系数换时方程。将方程限制在任意有界谱段，按 $W^0_\infty(1)=M$ 直接积分，再放宽谱段，即得 (1)。对任意允许的 $\tau$ 有 $G_\tau W^\tau_\infty=W^0_\infty$，单射性给出带指数图的结论。特别是当 $\mu<1$ 时，(1) 中的正指数本身已被证明合法。

## 纯光向参数

10 在讨论中所取的路径为
$$
        H_s=\frac{1-\tanh(s-\sigma)}2,\qquad
        \Theta_s=1-H_s \qquad(\sigma>0\ \text{固定}).
$$
取
$$
      \mu_s=\frac{2 H_s-(1-\theta)}h,\qquad
      \nu_s=\frac{1-\theta}{h}.
$$
则 $\mu_s=e^{2\sigma}-1+O_\sigma(h)$、$\nu_s=1+O(h)$。在联合谱上分拆两份光动量，正好得到
$$
 \boxed{\quad
    \big\langle u_{H_s},e^{\Theta_s P} G_s F\big\rangle
      =\langle W_{\mu_s,\nu_s}(s),F\rangle
      \ \longrightarrow\
      \left\langle \exp\!\left[((\log 2)/2-\sigma)B\right]M,F\right\rangle.
       \quad}                                                       \tag{4}
$$
若 $\Theta_s>\theta$，左端须按右侧的谱分拆理解，不先在整个二次空间作用 $e^{\Theta_s P}G_s$。误差为 $O_\sigma(e^{-\kappa s})\|F\|$，且可在任意 $0\le\tau<\sigma$ 的 $e^{\tau B}$ 图使用。$\sigma=0$ 时 $\mu_s\to0$，本页不能在该端点沿用此上盖。

取单位首态 $F=v$，$\lambda$ 为其谱点，由 (4) 和[带边向量 (1)](horizon.md)，
$$
     \lim_{H\downarrow0} H^{\lambda/2}
           \langle u_H,e^{(1-H)P}v\rangle=2^{-\lambda} b .
$$
这里 $H_s^{\lambda/2}e^{s\lambda}\to e^{\sigma\lambda}$，故该式与 $\sigma>0$ 的选择无关。未从上述公式得到 $b\ne0$ 或带边范数的所需上盖。
