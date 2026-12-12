# 长度变量上的局部主项和交叉能量

沿用[两预解压力 (1)](pair.md)的候选输入及记号。补用 02 [质量图恒等式 (2)](../../../20261211-ising-c4-02-entropy/front/variance.md#磁波的质量图恒等式)、[内部质量型 (1)–(3)](../../../20261211-ising-c4-02-entropy/review/internal.md)和相应上游。短距端要求 $w(u)=O_X(u^a),\ a>1$，$K_X(u)\sim A^2u^{-2\Delta}$，$\delta=\Delta-1/2$，$C=4B h_Q(1)$。本页用实波和实部内积。

以 $\mathcal R$ 表全部 $R_z^j(m)=(m^2+z)^{-j}$ 的有限实线性组合，$z>0$，$j=1,2,\ldots$。设
$$
 \begin{gathered}
   J_P f=A^{-1}P^{-\delta}J[f(\cdot/P)],\quad
   d\rho_P(m)=A^{-2}P^{-2\delta}d\rho_X(Pm),\quad
   H_P=M^2/P^2,\quad \kappa_P=P^2\Lambda^2,\\
   S=-\partial_m^2-(2\delta-1)m^{-1}\partial_m,\qquad
   Lf=m^2 f \pmod{\text{常数}},\qquad
   Y_P f=\sqrt P\,(J_P Sf-\kappa_P J_P f).
 \end{gathered}
$$
$L$ 去掉无穷端常数后作用于 $\mathcal R$，特别 $LR_z=-zR_z$。$S$ 也保持 $\mathcal R$。按 02 [零向迹 (2)](../../../20261211-ising-c4-02-entropy/front/magnetic.md#约定及结论)，$-Y_P R_z/(4\sqrt P)$ 是换单位后零向迹扣除 $\Delta$ 倍真空腿再乘 $(H_P+z)^{-2}$ 的波。以下能量等式无须把它读作应力。

## 三个二次型

令 $c_\rho=1/(2\pi\Gamma(2\delta))$，$d\rho_Q=c_\rho m^{2\delta-1}dm$。在参考长度平方 $s>0$ 上取测度 $d\omega=s^{\delta-1}ds$。以 $\mathcal H$ 记参考等距变换，对 $u>0$ 由
$$
           \mathcal H[e^{-u m^2}](s)=
             (c_\rho/2)^{1/2}2^{-\delta}u^{-\delta}e^{-s/(4u)}
$$
指定。两侧的 Gram 相等，热波张成稠密由 Laplace 唯一性。令
$$
   b=\tfrac32+\delta,\qquad
   c_*=\frac{C}{4c_\rho\Gamma(b)\,\mathrm B(5/2,5/2)\Gamma(7/2-\delta)},
   \qquad
   D(f,g)=c_*\int s^{3/2}(\mathcal H f)(s)(\mathcal H g)(s)\,d\omega(s).
$$
则对 $f,g\in\mathcal R$，
$$
 \boxed{\begin{aligned}
   \sqrt P\,\langle J_P f,Y_P g\rangle &\longrightarrow D(f,g),\\
   \langle H_P^{1/2}Y_P f,H_P^{1/2}Y_P g\rangle
       -\tfrac12\langle Y_P Lf,Y_P g\rangle
       -\tfrac12\langle Y_P f,Y_P Lg\rangle
                                  &\longrightarrow 8D(f,g),\\
   \limsup_{P\to\infty}\|Y_P f\|^2
                  &\le 2 D(f,S f)
                   =2c_*\int s^{5/2}|\mathcal H f|^2\,d\omega .
 \end{aligned}}                                                     \tag{1}
$$
例如第二行的 $f=R_z,g=R_y$ 给两波以 $H_P+(z+y)/2$ 为权的配对。其主项严格是同一长度乘法型的八倍。第二、三行分开为有界性和一次约束，暂未确定无质量权的 Gram 极限。

## 压缩

若 $F$ 为 $m^2$ 的有理式，极点均在负实轴上且 $F(m)=O(m^{-2})$，由[参考修正 (3)–(5)](correction.md#质量-laplace-逆的分段界)有
$$
                P\int F(m)\,d(\rho_P-\rho_Q)(m)=o(1).               \tag{2}
$$
这里及下文均可带任意固定阶正预解参数导数，在参数的紧段上一致。确实 $F$ 满足该稿 (3)，可取衰减指数 $2>2\delta$。$O(m^{-2})$ 中用 $m$ 表质量本身。

记 $K_P(f,g)=\langle J_P f,\kappa_P J_P g\rangle$，$K_0(f,g)=\int f'g'\,d\rho_Q$。由分部 $K_0(f,g)=\int f Sg\,d\rho_Q$，无端点项。[两预解压力 (1)](pair.md)和 (2) 给
$$
    P(K_0-K_P)(f,g)\ \longrightarrow\ D(f,g).
                                                                    \tag{3}
$$
为核验 $D$ 的长度写法，在两个热测试上，$s^{3/2}$ 的配对为
$4 c_\rho\Gamma(b)(uv)^{3/2}/(u+v)^b$。取两槽实 Laplace 变换即为该稿末式除以 $c_*$ 时所用的核，零系数时直接相乘。预解幂用参数微分。此外
$$
               \mathcal H(Sf)=s\mathcal H f,\qquad
    S R_z=4[(2-\delta)\partial_z+z\partial_z^2]R_z .
$$
可先在热波用 $S e^{-um^2}=4u(\delta+u\partial_u)e^{-u m^2}$，再作 Laplace 变换。由 (2)–(3) 得 (1) 首式。

## 全重数能量

写 $U_z=J_P R_z,\ D_z=(2-\delta)\partial_z+z\partial_z^2$，$\bar L=H_P+(z+y)/2$。含 $\bar L$ 的配对按型域读取。由上述 02 质量型，
$$
       \langle\kappa_P U_z,\bar L\kappa_P U_y\rangle
                          =4K_P(R_z,R_y).
$$
具体地，用同一有界抛物近似 $F$ 作用在两波上，将 $\bar L$ 取作两端质量型的平均。二重对易子给 $\Gamma(F,F)$，余下两项含 $(H_P+z)U_z$ 或 $(H_P+y)U_y$，均被 $F^2$ 消去。正是 02 [质量图恒等式证明](../../../20261211-ising-c4-02-entropy/front/variance.md#磁波的质量图恒等式)的反对偶消项和强图极限。比例 $P$ 只改变质量和位置单位，$\Gamma(\kappa_P,\kappa_P)$ 在 $H_P$ 的单位下是 $4\kappa_P$。同一证明给 $Y_P R_z$ 及有限阶参数导数在图域内。也可对截断乘子在正预解参数局部取差分，二重对易子的图式对两参数分别求导后，右端由各阶磁长度界控制，截断逼近差的右端由支配收敛趋零。

因此展开后
$$
 \begin{aligned}
    \frac1{4P}\langle Y_P R_z,\bar L Y_P R_y\rangle
         &=\mathcal D K_P(R_z,R_y)
             +4\int (D_z R_z)(m^2+(z+y)/2)(D_y R_y)\,d\rho_P ,\\
       \mathcal D&=5-2\delta+2(z\partial_z+y\partial_y)
                                 -\tfrac{z-y}2(D_y-D_z).
 \end{aligned}                                                       \tag{4}
$$
这里用 $(m^2+y)D_y R_y=-(2-\delta)R_y-2y\partial_y R_y$。当 $(K_P,\rho_P)$ 换成 $(K_0,\rho_Q)$，右端为零。可在质量变量直接分部，用 $S1=0$、$[S,[m^2,S]]=8S$ 验证。具体地把 $\kappa_P$ 换成 $S$、$J_P$ 换成恒等，上一式用到的配对即 $\int(S R_z)(m^2+(z+y)/2)(S R_y)d\rho_Q=4K_0(R_z,R_y)$，且 $S R_z=4 D_z R_z$。

按 (2)–(3) 从 (4) 得极限 $-4\mathcal D D(R_z,R_y)$。这一核齐次次数为 $-\tau=-(7/2-\delta)$，且
$$
                     (D_y-D_z) D(R_z,R_y)=0
$$
由长度乘法即得。因此 $\mathcal D D=-2D$。取任意固定阶两参数导数时，(1) 第二行中的 $L$ 与求导相容，其作用正是把 $-zR_z$ 的导数保留整项。这证明第二行。

## 长度窗的一次矩

对 $f\in\mathcal R$ 用[参考修正稿](correction.md)的 $G_{f,T}$，从 $f=R_z$ 的 $G_{z,T}^{\rm res}$ 线性延拓并允许参数微分。设
$$
      W_{P,f}(T)=\sqrt P\,\mathbf1_{\kappa_P\le T}J_P G_{f,T} .
$$
则
$$
 \boxed{\begin{aligned}
    \int_0^\infty\|W_{P,f}(T)\|^2 dT &\longrightarrow D(f,f),\\
    \|Y_P f\|^2 + 2\int_0^\infty T\|W_{P,f}(T)\|^2 dT
                                       &\longrightarrow 2D(f,Sf),\\
                    Y_P f &=\int_0^\infty W_{P,f}(T)\,dT .
 \end{aligned}}                                                      \tag{5}
$$
第一行是参考修正稿 (1) 换单位。用[长度截断 (5)](../length/upper.md#任意参考维数下的长度截断)的支撑分解，
$$
     \|\kappa_P J_P f\|^2
       = \int_0^\infty 2T\|J_P G_{f,T}\|^2dT
                         -P^{-1}\int_0^\infty 2T\|W_{P,f}(T)\|^2dT .
$$
第一项与参考谱同一项之差乘 $P$ 后趋零。事实上参考修正稿 (3) 中的双尾核多乘 $2T=2t^2$ 时零端更易积，无穷端由指数吸收，只增大角界中的幂，其余步骤不变。在参考谱上 $\mathcal H G_{f,T}=\mathbf1_{s>T}\mathcal H f$。要核验该式，可先与热波配对，用
$\int_0^\infty e^{-a m^2}j_\delta(m\sqrt{s})d\rho_Q(m)=c_\rho\Gamma(\delta)a^{-\delta}e^{-s/(4a)}/2$，在每个 $s$ 逐次幂积分即得。故参考项恰为 $\|Sf\|_{L^2(\rho_Q)}^2$。再展开 $\|Y_P f\|^2$，交叉项用 (3)，得 (5) 第二行，从而得 (1) 的上盖。第三行由
$\int G_{f,T}dT=S f$ 和 $\mathbf1_{\kappa_P>T}J_P G_{f,T}=\mathbf1_{\kappa_P>T}J_P f$ 得到。前一等式先在参考谱用 $\mathcal H$，再按两端对 $m$ 连续得逐点。固定 $P$ 的各积分在通常范数收敛，由参考修正稿中 $G$ 的尾界及原点的实射线积分即可。

这些极限仍在实预解函数的有限张成上。没有用强极限替换 $P$ 依赖的磁质量空间，也没有从 (5) 第一行推断独立长度窗上的点值。
