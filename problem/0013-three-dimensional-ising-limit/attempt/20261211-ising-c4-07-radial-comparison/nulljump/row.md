# 两行配对的微分式

Lacia，ising-c4-07。采用[幂下盖](power.md)的伸缩不变概率、完整换轴、速度饱和、三变量对称式及奇行的混合二重对易子等候选前提。在同一份实际增广网上令单个剪切偏振系数 $D=1$，写
$$
   \sigma=\sqrt{\pi_{\rm c}/2},\qquad \delta=4F(1,0,1),\qquad
      \epsilon=\sqrt\delta,\qquad B=\langle Z,\nu(1)Z\rangle .
$$
本组稿的目标是把[原下盖 (1)](power.md#结论)的幂明确取为三。后两步见[循环消去](eliminate.md)和[三次下盖](cubic.md)。不要求先由 02 的角压力式控制 $\|d\|^2/B$，不假设角联络与角能量对易。本页和后两页仍待独立核验。

## 两条近似的一元公式

用 04 [奇偏振 (2)–(4b)](../../20261211-scale-information/relative/triangle.md#剪切的两种传递) 的 $W=J_w\mathcal S,T=J_t\mathcal C$ 及[本端转动图](polar.md)。$e_p(r)=e^{-pr}$，$p>0$。横反射奇、偶两行是
$$
     Z_{p,w}=\sigma p W e_p,\qquad Z_{p,t}=Z-\sigma p T e_p
$$
在真长度 $\lambda=\Lambda>0$ 上的限制。$J=MS$ 取[静止标架](../commutator/boundary.md)的方向，$J J_w=2i M J_t$。$G(f)$ 为位置概率作用在 $f(v)$ 上的乘子，$\nu(y)=1-G(e^{iyv})$，$\kappa=\Lambda^2$。对 $x,y,z>0$，记 $s=x+z,\ r=x-z$，以及
$$
 \begin{aligned}
    E_y(x,z)&=\langle Z_{x,w},\nu(y)Z_{z,w}\rangle,\qquad
    C_y(x,z)=\langle Z_{x,w},\nu(y)Z_{z,t}\rangle,\\
    L_y(x,z)&= C_y(x,z)/x-C_y(z,x)/z .
 \end{aligned}
$$
均为实数，由 [06 三变量 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md) 对四种符号的实性。以下常数对各概率一致，$\epsilon$ 充分小。

存在两个次数为 $-3$ 的实齐次函数 $h(s,y),k(s,y)$，满足
$$
       \boxed{\quad
          8 y^2 k_s=(y\partial_y^2-2\partial_y-y\partial_s^2)
                                (y^2 h).
               \quad}                                               \tag{1}
$$
$s,y$ 在任意正紧段时，$m=\min(x,z)$ 允许趋零，有
$$
  \boxed{\begin{aligned}
      \frac{4E_y(x,z)}{y^2}
                &= \frac{2\pi_{\rm c} xz}{s(s+y)^2}
                            +xz\,h(s,y)+O(\epsilon\sqrt m),\\
      \frac{4xz\,L_y(x,z)}{y^2}
                &= xz\,r\, k(s,y)+O(\epsilon\sqrt m).
  \end{aligned}}                                                     \tag{2}
$$
即使 $x=z$ 也保持误差，不除以 $r$。本页从一开始直接用两枚真实指数波。

## 奇行近似与转动

按[统一图误差 (3)–(4)](polar.md#半阶长度谱的缺量)，在角空间可取奇行单位向量 $b$ 使
$$
       \|W e_p-I_b e_p\|\le C\epsilon p^{-1/2},\qquad
        I_b f=b f(\lambda)\quad(\lambda>0)
       \tag{3}
$$
且 $I_b$ 在长度零上补零。只须在 $p=1$ 用该页 Poisson 估计，再作真实伸缩。令 $D_p=(p^2+M^2)^{1/2}$，按 04 [径向距离 (5)](../../20261211-scale-information/relative/radial.md#两个偏振)、[统一式 (3)](../../20261211-scale-information/relative/uniform.md#两个强逼近) 有
$$
  \begin{aligned}
       \Delta_p&=\kappa W e_p-W(r^2e_p)
                   =2\Pi_w U_p/(\sigma p^3),\\
       \|D_p\Delta_p\|&\le C\epsilon p^{-3/2},\qquad
          \|\Delta_p\|\le C\epsilon p^{-5/2}.
  \end{aligned}                                                       \tag{4}
$$
这里 $W$ 括号中 $r$ 只表参考长度，$U_p=\mathscr R(p)\nu(p)Z$。$\kappa W e_p$ 的普通范数至多 $C p^{-5/2}$，直接用长度支撑，亦适用于 $I_b$。

固定 $g(v)=\sin(yv)$，简写 $G=G(g)$，有
$$
  \boxed{\quad
        \|D_p^{-1}JG W e_p\|
          \le C p^{-1/2}\big(y/p+(y/p)^2\big).
       \quad}                                                        \tag{5}
$$
此处只用[带符号转动 (3)–(6)](../wave/signed.md#参数导数的消去)的较粗版，使常数对 $D=1$ 一致。具体在 $p=1$，对 $\nu(q)Z_1$，该稿 (4) 的首项用 $|h'_q(v)-h'_q(0)|\le C|qv|$ 及 $\|\Lambda Z_1\|^2=\pi_{\rm c}/4$，在 $|q|\le2$ 是 $O(|q|)$。次项用该稿所引[普通参数导数 (4)](../wave/regular.md)，乘 $q^2$ 后至多 $C|q|^{3/2}$。低自旋直接用 $|J|\le2M$ 及 $\|\nu(q)Z_1\|\le C q^2\|\kappa Z_1\|$。在 $|q|\ge2$，同稿 (6) 中的 $\|M\nu(q)Z_1\|$ 可粗用 $C q^2\|\Lambda Z_1\|$，普通范数可用 $C|q|\|\Lambda Z_1\|$，代入 (4) 仍给 $C q^2$。另两项 $\|\partial_q\nu(q)Z_1\|,\|M\partial_q\nu(q)Z_1\|$ 分别为 $O(1),O(|q|)$，$u'$ 项同所引原式。横反射给负参数，$\sin$ 用两指数之差。恢复 $p$ 即得 (5)。由此也可在固定 $y$ 对 $g$ 作扩大支撑截断再去掉，转动在 $D_1$ 图的反对偶中有界且弱收敛，因位置截断只把 $q$ 用有各阶统一绝对矩的近似单位卷积。

## 混合式直接在指数波上读

设
$$
    H_y=G(v^2 y\cos(yv)-2v\sin(yv))+y G(\cos(yv))\kappa,
    \qquad |H_y|\le 4y\kappa .
$$
由 04 [混合式 (4a)–(4b)](../../20261211-scale-information/relative/triangle.md#只撤去一个二次位置权)，仍将两份 $J$ 留在 $G W$ 上，得
$$
 \begin{split}
    &\langle JG W e_x,\kappa W e_z\rangle
         +\langle \kappa W e_x,JG W e_z\rangle\\
    &\quad-\langle GJ W e_x,\kappa W e_z\rangle
         -\langle \kappa W e_x,GJ W e_z\rangle
       =\langle W e_x,H_y W e_z\rangle .
 \end{split}                                                         \tag{6}
$$
末两项按 $GJ W e_p=(2i/\sigma)G Z_{p,t}$ 读，普通向量。为避免在 $r=0$ 使用非零边值作质量型测试，先取 $e_x-e_R,e_z-e_R$，$R$ 足够大。先保留 $G$ 的空间光滑紧截断，按 04 稿撤除二次位置权。再撤 $G$ 的截断，用 (5) 下的弱图收敛。右端截断版的剖面及一阶导数给 $C_y\kappa$ 上盖，按二阶矩逐纤维支配收敛。最后 $R\to\infty$，有
$$
 \begin{gathered}
     \|\kappa W e_R\|_{\operatorname{Dom}M}=O(R^{-3/2}),\qquad
     \|D_1^{-1} JG W e_R\|=O_y(R^{-1/2}),\\
     \|G Z_{R,t}\|\le C y^2\|\kappa Z_{R,t}\|=O_y(R^{-3/2}).
 \end{gathered}
$$
第一项用 (4) 及 $W(r^2e_R)$ 的正弦图范数。第二项用 $D_R/D_1\le R$。最后一项用质心零。故 (6) 在所列解释下成立。

将 (6) 四处 $\kappa W e_p$ 换成 $W(r^2 e_p)$，然后将前两项的 $J$ 移回。因为 $W(r^2 e_p)$ 在 $\operatorname{Dom}J$ 且在质量型域，这一步可作。写
$$
      A(x,z)=\langle W e_x,GJ W e_z\rangle
             =-2C_y(x,z)/(\sigma^2 x).
$$
末式来自奇偶间只保留 $-i\sin(yv)$ 及 $J J_w=2i M J_t$。于是替换后的左端是
$$
       (\partial_z^2-\partial_x^2)(A(x,z)-A(z,x))
                  =\frac8{\sigma^2}\partial_s\partial_r L_y .
$$
这里 $GJ W(r^2 e_z)=\partial_z^2 GJ W e_z$，直接对 $Z_{z,t}$ 的有理质量波求导即可。右端用 (3) 换成 $\langle I_b e_x,H_y I_b e_z\rangle=:R(s,y)/\sigma^2$，只依赖 $x+z$，因 $H_y$ 是真长度乘子。故
$$
  \boxed{\qquad 8\partial_s\partial_r L_y=R(s,y)+\mathcal E_y(s,r) .\qquad}
                                                                    \tag{7}
$$
$y$ 在固定正紧段，$s$ 有固定正下限时，误差满足
$$
 \begin{array}{ll}
      |\mathcal E_y|\le C\epsilon \min(x,z)^{-5/2},
                    &s\ \text{有固定上限},\\
      |\mathcal E_y|\le C\epsilon s^{-2},
                    &s\ge1,\quad |r|\le s/2 .
 \end{array}                                                         \tag{8}
$$
核对第一行。$JG W e_x$ 与 $\Delta_z$ 的配对由 (4)–(5) 上盖为
$$
        C\epsilon x^{-1/2}(y/x+(y/x)^2)\max(1,x/z) z^{-3/2}.
$$
若小端是 $x$，则 $z$ 离零；若小端是 $z$，则 $x$ 离零。两种都够用。$G Z_{x,t}$ 在小 $x$ 仍有普通上盖，由 $\|GZ\|+\sigma x\|Te_x\|\le C_y+C\sqrt x$。交换两变量同理。对 $H_y$ 的两份误差，将 $\kappa$ 放在没有差的那一端，用 (3) 与 $\|\kappa W e_p\|+\|\kappa I_b e_p\|\le C p^{-5/2}$。第二行同样，因 $x,z$ 与 $s$ 同阶。

## 恢复 $h,k$

令
$$
 \begin{aligned}
       T_0(s,y)&=\sigma^2\langle I_b e_x,(I-G(\cos(yv))) I_b e_z\rangle ,\\
       T_{\rm ref}(s,y)&=\frac{\pi_{\rm c} y^2}{2s(s+y)^2},\\
       h(s,y)&=\frac4{y^2}(T_0-T_{\rm ref}),\qquad
       k(s,y)=-\frac1{2 y^2}\int_s^\infty R(t,y)\,dt .
 \end{aligned}                                                       \tag{9}
$$
$T_0$ 次数为 $-1$，$R$ 次数为 $-2$，按换单位及 $\nu$ 的径向表示即可。$|R(t,y)|\le C y/t^3$。直接求导，
$$
   R=(y\partial_y^2-2\partial_y-y\partial_s^2)(T_0-\sigma^2/s) .
$$
这里用到 $\partial_s^2$ 在长度指数上产生 $\lambda^2$。上述微分算子消去 $T_{\rm ref}-\sigma^2/s=-\sigma^2(s+2y)/(s+y)^2$，直接将分式代入即验。因此得到 (1)。所有微分只用位置二阶矩，两次以上的纯 $s$ 微分还可在 $s$ 的正内段任意进行。两变量的更高正则性由齐次性得到。

由 (3) 及 $\|\nu(y)\|\le2$，$E_y(x,z)/(xz)=T_0(s,y)+O(\epsilon/\sqrt{xz})$，得 (2) 首式。对次式，用 $L_y(s,0)=0$（此处两自变量指 $s,r$）和固定 $r$ 下 $L_y(\infty,r)=0$，由 $GZ_{p,t}=O_y(p^{-3/2})$ 得后一项。将 (7) 在 $[s,\infty)\times[0,r]$ 作定向二重积分。余项按 (8) 在远端可积。在 $r\ge0$ 的有界段由
$$
   \int_s^{s_1}\int_0^r (t-u)^{-5/2} du\,dt\le C(s-r)^{-1/2}
$$
控制；负 $r$ 对称。故 $L_y=y^2 r k(s,y)/4+O(\epsilon/\sqrt m)$。这给 (2) 的全部误差。下一步用[四个符号的循环](eliminate.md)处理两份函数。
