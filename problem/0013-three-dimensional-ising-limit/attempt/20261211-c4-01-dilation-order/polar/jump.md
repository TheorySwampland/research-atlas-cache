# 同窗三次取等排除近似跳跃

本端 ising-01，Lacia。候选。继承[角点稿](corner.md)和[热核稿](thermal.md)全部候选输入，另用 t13s [盒边给出的热臂下盖 (1)](../../20261211-tangent-uniqueness/scale/boundary.md)。这里不要求几何角点。一个近似跳跃点和下述平移条件已足够，因而覆盖球、光滑域及任意有近似跳跃的有界紧支 BV 窗。不假设两场的混合三次序。文末另列无需平移条件的内部跳跃版本。

## 结论

沿用[角点稿 (1)](corner.md)的同一场固定伸缩、全排名最优比 $m(X,Y)=1<m(Y,X)$ 及其共同短距紧族 $\mathcal K$。取非负有界紧支体窗 $h$，$S=\operatorname{supp}(h\,dx)$。若存在 $x_0$ 和单位向量 $e$，使
$$
     h(x_0+r x)\longrightarrow
      a_-+(a_+-a_-)\mathbf1_{\{e\cdot x>0\}}
                       \quad\text{于局部 }L^1,\qquad a_+>a_-\ge0,
                                                                    \tag{1}
$$
并满足
$$
            \int_{S^c} h(x-t e)\,dx=O(|t|)
                                           \qquad(t\to0^\pm),       \tag{2}
$$
则
$$
       \boxed{\qquad
       \sup_{(U,V)\in\mathcal K}P_U(h)/P_V(h)<1 .
       \qquad}                                                      \tag{3}
$$
对有共同支撑盒与共同密度上盖的 $L^1$ 紧族，只要每枚窗满足条件，间隙对族一致。另作正伸缩、平移、旋转及正幅度改变仍成立。$P_Z(h)$ 是虚磁荷商 $J_Z(th)$ 的三次系数。

若 $h$ 为 BV 窗，(2) 左边由 $|t|\|D_e h\|_{\rm TV}$ 上盖，先磨光、对平移积分再送回即可。若支撑为球且 $h$ 在内侧到达某个球面点时有严格正的连续极限，(1) 在该点成立，(2) 只需球面厚度 $|t|$ 的体积上盖。更一般地，支撑边界的 $|t|$ 内层体积为 $O(|t|)$ 时，不需要对 $h$ 在内区的变化作任何限制。

## 热幂与二阶必要条件

[热核稿 (1)–(3)、(7)](thermal.md)的远侧热核 $B_Z$ 现在满足
$$
       c(R/r)^{p_-}\le B_Z(r)/B_Z(R)\le C(R/r)^{p_+},
                      \qquad 1<p_-\le p_+<2,\quad r\le R .          \tag{4}
$$
确实，原格远侧因子在两半径的比值与 $1/P(nr,nR)$ 可比，先取定两物理半径再送格径 $n\to\infty$，用[盒边下盖 (1)](../../20261211-tangent-uniqueness/scale/boundary.md)及连续因子传递。原有下指数大于一。必要时调小 $\gamma$。特别是 $|\nabla B_Z|$ 局部可积，$W_Z=B_Z*h$ 是 $C^1$ 函数。

以下反设 $P_U(h)=P_V(h)$，置 $\Delta=P_V-P_U$，同记其对称三线性极化。写
$$
 \begin{aligned}
   D_Z(x)&=6P_Z(h,h,\delta_x),&
   K_h(x,y)&=6\Delta(h,\delta_x,\delta_y),\\
   H_Z(r)&=\int_0^r(r-s)s A_Z(s)\,ds,&
   I_Z(r)&=H_Z'(r) .
 \end{aligned}
$$
$A_Z$ 是近端热核。由[角点稿 (3)、(6)](corner.md)，$D_V-D_U$ 在 $S$ 上恒零，且
$$
        \lambda:=\lim_{r\downarrow0}H_U(r)/H_V(r)
                      =W_V(x_0)/W_U(x_0)>0 .                       \tag{5}
$$
还必有
$$
                 W:=W_V-\lambda W_U\ge0\qquad\text{于 }S.          \tag{6}
$$

证明 (6)。沿任意 $h(1+t w)$ 的两向扰动，$\Delta$ 的非负性给 $K_h$ 在 $S$ 上半正定。确实先在 $hw$ 上得到，$w$ 任意有界实函数，再用每个支撑点的小邻域限制质量归一逼近点质量。核连续因为近三点同聚部由 $C r^3 K_Z(r)$ 上盖，远离三点同聚时可用[近对融合](thermal.md)。对两点 $x,y$ 之差使用半正定性，由 $3p_Z(x,x,z)=K_Z(|x-z|)$ 得
$$
        0\le\tfrac12[K_h(x,x)+K_h(y,y)-2K_h(x,y)]
                 =\int [T_V(x,y;z)-T_U(x,y;z)] h(z)\,dz .
$$
这里 $T_Z$ 取[热核稿 (1)](thermal.md)的定义。记 $d=|x-y|\downarrow0$，则
$$
            \int T_Z(x,y;z)h(z)\,dz
                     =A_Z(d)\,[W_Z(y)+O(d^\eta)]                   \tag{7}
$$
对某个 $\eta>0$。在 $|z-y|\gg d$ 由相对融合误差及 $B_Z(s)s^{-\eta}$ 局部可积得到，在余下小球内二点腿及三次核总费用 $O(d^3K_Z(d))=O(d^{3-p_+} A_Z(d))$，热主项本身也有同一上盖。

取 $y$ 为 $\{h>0\}$ 的密度点，则对每个小 $r$ 可选 $x\in S$ 使 $|x-y|/r\to1$。由 $|A_Z'|\lesssim A_Z(r)/r$ 可在 (7) 换回 $r$，代价为相对 $o(1)$。将得到的不等式对 $0<s<r$ 用 $(r-s)s\,ds$ 积分，由 (5) 得 $W(y)\ge0$。连续性延到 $S$ 便得 (6)。

## 两份平移迫使另一条势相同

记 $\tau_t h(x)=h(x-t e)$。由[角点稿 (4)](corner.md)及其卷积项的三阶导数，有 $D_Z\in C^{3,\gamma_0}$ 于固定紧集，某个 $\gamma_0>0$。具体地，对 $\nabla^3 A_Z$ 在球内用 $C A_Z(s)s^{-3}$ 积分，在外面用位移乘 $C A_Z(s)s^{-4}$，给卷积三阶导数的连续模 $O(A_Z(r))=O(r^{\gamma_0})$。$D_V-D_U$ 在 $S$ 上直至三阶的全部导数都为零，因为在 $\{h>0\}$ 的密度点若首个非零 Taylor 项存在，会在一个开锥内排除零点，再用这些密度点在 $S$ 中稠密。

在 $S^c$ 中平移窗有质量的点距 $S$ 至多 $|t|$。故按 (2)，
$$
          0\le\Delta(h,h,\tau_t h)
             =\tfrac16\int(D_V-D_U)(x)\tau_t h(x)\,dx
             =O(|t|^{4+\gamma_0}) .
$$
平移不变性给 $\Delta(h+\tau_t h)=O(|t|^{4+\gamma_0})$。取任意 $|v|\le Ch$。对 $h+\tau_t h+s v$ 用 $\Delta\ge0$，正负 $s$ 都取，二、三次项系数一致有界。由 $s=\pm|t|^{2+\gamma_0/2}$ 得
$$
            |\Delta(h+\tau_t h,h+\tau_t h,v)|=o(t^2).
$$
同理 $\Delta(h,h,v)=0$，且 $|\Delta(\tau_t h,\tau_t h,v)|\le C\Delta(\tau_t h,\tau_t h,h)=O(|t|^{4+\gamma_0})$，这里用一阶势在全空间非负，由允许增加任意正窗得到。相减即
$$
    \boxed{\qquad
      \Delta\left(\frac{\tau_t h-h}t,\frac{\tau_t h-h}t,v\right)
             \longrightarrow0\qquad(|v|\le C h).
    \qquad}                                                        \tag{8}
$$
这一步只需 $\int_{S^c}\tau_t h=o(|t|^{1-\gamma_0})$，(2) 是方便核对的充分条件。未在支撑之外假定二阶型有符号，也未把二阶分布导数当成有限测度。

## 对两个源槽各求一次导数

以下省去场下标，$\partial$ 表沿 $e$ 的一阶导数。证明
$$
 \begin{aligned}
   E(x)&=6\iint \partial_y\partial_z p(x,y,z)h(y)h(z)\,dy\,dz\\
       &=S_1(x)-2\int(\partial A)(x-y)h(y)(\partial W_Z)(y)\,dy ,\\
   S_1&\in C^2,\qquad
   |\nabla^2S_1(x+w)-\nabla^2S_1(x)|\lesssim |w|^\eta A(|w|)
 \end{aligned}                                                      \tag{9}
$$
对某个 $\eta>0$。这里把径向核写成向量函数，$\partial A(x-y)$ 指对其差向量求导。特别 $E$ 连续，且由 (8) 得
$$
                  E_V(x)=E_U(x)\qquad(x\in S).                    \tag{10}
$$

先补一个混合导数细节。在 $d=|x-y|\ll u=|z-y|$ 时，用独立坐标 $a=x-y,c=z-y$，令 $R=T(x,y;z)-A(d)B(u)$。有
$$
        |\nabla_a^k\nabla_c^l R|\lesssim_{k,l}
               d^{-k}u^{-l} A(d)B(u)(d/u)^{\eta_1}
                                                         \quad(k+l\le5) .
                                                                    \tag{11}
$$
同样各阶的 $T$ 可去掉末因子。确实，在 $a,c$ 处取半径各为小固定倍的 $d,u$，按各自半径归一成六变量单位盒。余项零阶相对 $A(d)B(u)$ 有 $C(d/u)^\gamma$ 上盖。任一固定高阶的纯坐标导数相对上盖 $C_j (u/d)^N$，$N$ 与阶数无关。$a$ 方向用[热核稿 (8)](thermal.md)，$c$ 方向用该稿 (5) 证明中的外点整块平移高阶界。乘内区为一的光滑截断，纯导数上盖仍成立。以 $\xi$ 记六维频率，Fourier 变换由
$$
                    C_j\min\{(d/u)^\gamma,(u/d)^N|\xi|^{-j}\}
$$
上盖，取最大频率坐标分部积分即可。乘 $|\xi|^{k+l}$ 积分，取 $j$ 充分大，得到某个 $\eta_1>0$ 的 (11)。特别不用近距离去支付外腿导数。

写 $d_1=|x-y|,d_2=|x-z|,u=|y-z|,L=\max(d_1,d_2,u)$。令
$$
 R_1(x;y,z)=6\partial_y\partial_z p(x,y,z)
       -(\partial A)(x-y)(\partial B)(z-y)
       -(\partial A)(x-z)(\partial B)(y-z).
$$
对 $0\le j\le3$，
$$
 \begin{aligned}
   |\nabla_x^j R_1|\lesssim{}&
         L^{-j-2}K(L)(L/u)^{p_++1}\\
        &+\sum_{i=1,2:\ d_i<u/C_0}
              d_i^{-j-1} A(d_i)\frac{B(u)}u(d_i/u)^\eta .
 \end{aligned}                                                      \tag{12}
$$
取 $\eta<\min(\gamma,\eta_1,2-p_+)$。若 $d_1\ll u$，有 $\partial_z=\partial_c,\ \partial_y=-\partial_a-\partial_c$，由 (11) 得第二行。近对热主项的两次导数在扣除后还留 $A(d_1)(\partial^2 B)(z-y)$，其上盖由第二行吸收，因为多出 $d_1/u$。显式二点及另一枚已扣的热项只按 $u$ 求导。$d_2\ll u$ 情形相同。若 $u\ll L$，对 $y,z$ 作内对再用 (11)，$\nabla_x$ 全部为外点导数，另外两次至多花 $u^{-2}$，显式热项花 $(L/u)^{p_++1}$ 即够。其余距离都可比时，用[热核稿 (8)](thermal.md)在单位盒上的纯导数及同样的截断插值即可。

上述 $\partial_y\partial_z p$ 也是局部可积的分布导数。为核对，可先在尺度可比时用 $|\nabla_y p|\lesssim K(L)/L$，有近对时对最小边 $d$ 用粗界 $C K(L)/d$，由 (11) 及显式二点得到。挖去最小边小于 $\delta$ 的管，分部积分产生的边界项在 $L\asymp s\gtrsim\delta$ 的二幂层至多 $C\delta^2 s^3 K(s)/\delta$，可和且趋零，零阶更小。二阶导数可用 $C K(L)/d^2$ 作局部可积上盖。故在 (8) 将两次差商移到核上时，所得为该导数沿两次短平移的平均，在固定有界区按 $L^1$ 收敛。由 $h,v$ 有界及支撑一致，极限即 $\int (E_V-E_U)v/6$。只待连续性便得到 (10)。

令 $S_1=\iint R_1 h h$，由 $\int(\partial B)(z-y)h(z)\,dz=-(\partial W_Z)(y)$ 得 (9) 中分解的符号。对 $S_1$ 的余量重复[角点稿 (4)–(5)](corner.md)的近远积分。具体地，在 $\min(d_1,d_2)\le4r$，(12) 第一行二阶项积分至多 $C r^2 K(r)$，因为 $p_++1<3$。$L\gg r$ 时用体积 $C r^3 L^3$。在远区用第三阶乘位移，至多
$$
                C r\sum_{s\gtrsim r\ \text{二幂层}} s K(s)
                   \lesssim r^2 K(r)\lesssim r^{2-p_+}A(r)
$$
由 $2\alpha>1$。第二行只须把上稿的 $B(u)$ 换成 $B(u)/u$，结合 $u^{-\eta}$ 仍可积，其二、三阶的 $d_i$ 指数恰为上稿三、四阶的指数。因此连续模为 $C r^\eta A(r)$。固定 $y\ne z$ 时，挖去 $x=y,z$ 的小球，(12) 中至多一阶乘球面积趋零，可以按分布在积分内求到二阶。这证明 (9)。$\partial A$ 也局部可积，故 $E$ 连续，(10) 成立。

## 热势的一阶接触

将 (1) 的点取为原点，$e=e_1$。此时 $E_Z$ 在原点有展开
$$
    E_Z(x)=\Pi_{2,Z}(x)
           +4\pi(a_+-a_-)(\partial W_Z)(0) I_Z(|x_1|)
           +o(|x|^2 A_Z(|x|)),                                    \tag{13}
$$
$\Pi_{2,Z}$ 为至多二次的多项式。由 (9) 只需对 $\partial A*(h\partial W_Z)$ 作展开。与[角点稿 (7)](corner.md)同理，将卷积内的密度换成截断的两侧常数乘 $(\partial W_Z)(0)$，差 $q$ 有界且 $\int_{|y|<s}|q|=o(s^3)$。对 $|y|\lesssim r=|x|$ 内的导数核，若 $|x-y|<\epsilon r$，由 $\partial A$ 的可积上盖至多花 $C\epsilon^{2+\gamma} r^2 A(r)$，余下区域再用 $q$ 的一次范数。Taylor 系数可按零点周围的二幂层估计。外段三阶余项与上稿的四阶同样按 $(r/s)^\gamma$ 可和。半空间主项的法向一阶卷积就是上稿计算的平面积分，奇异部分为 $-2\pi I_Z(|x_1|)$。由 (9) 的 $-2$ 得 (13)。

按 (10) 及较大侧的近似正密度，$\Pi_{2,V}=\Pi_{2,U}$。选 $x_r\in S$，$x_r/r\to e$，同[角点稿 (7)](corner.md)得
$$
        (\partial W_V)(0) I_V(r)-(\partial W_U)(0) I_U(r)
                                    =o(I_U(r)+I_V(r)).
$$
从零到 $r$ 积分并用 (5)，得 $\partial W(0)=0$。再由 (6) 及 $W(0)=0$，$\nabla W(0)$ 在开半空间 $x_1>0$ 的每个向量上的内积非负。故其切向分量也为零，即
$$
                          W(0)=0,\qquad \nabla W(0)=0 .            \tag{14}
$$

## 内侧的下一项

置 $G_Z(r)=\int_0^r(r-s)s B_Z(s)\,ds\asymp r^3B_Z(r)$，$r>0$，并奇延拓。由 (4)，卷积 $W_Z$ 在原点有展开
$$
        W_Z(x)=W_Z(0)+\nabla W_Z(0)\cdot x
               -2\pi(a_+-a_-)G_Z(x_1)
               +o(|x|^3 B_Z(|x|)).                                  \tag{15}
$$
这里的符号很重要。半空间卷积沿法向微分，平面积分扣除零点值后，主项是 $-2\pi\int_0^{|x_1|} s B_Z(s)\,ds$，因 $p_+<2$ 可积。再沿法向积分得 (15)。截断及平滑项的二阶余项可略去，因 $p_->1$。两侧常数的近似误差 $q$ 仍按上节处理。近段半径 $\epsilon r$ 内的 $B_Z$ 费用至多 $C\epsilon^{3-p_+}r^3 B_Z(r)$，零点处的梯度项按 $p_+<2$ 可和。外段在半径 $s$ 层的二阶 Taylor 费用除以 $r^3 B_Z(r)$ 后至多 $o_s(1)(r/s)^{p_--1}$，可和。

在较大侧的 $x_r$ 上用 (6)、(14)、(15)，因 $a_+>a_-$，得到
$$
                   \limsup_{r\downarrow0}
                        G_V(r)/G_U(r)\le \lambda .                 \tag{16}
$$
令 $N_Z(r)=r^{-6}H_Z(r)G_Z(r)\asymp K_Z(r)$，由 (5)、(16) 知 $\limsup_{r\downarrow0}N_V(r)/N_U(r)\le1$。由[热核稿 (3)](thermal.md)有 $N_V(r)=b^2N_U(\ell r)$。任意固定正整数 $j$，沿 $r,\ell r,\ldots,\ell^{j-1}r$ 连乘，得
$$
            \limsup_{r\downarrow0}
                      b^{2j}N_U(\ell^j r)/N_U(r)\le1 .
$$
但[二点迭代 (9)](../covariance/shape.md)给 $K_U(r)\le C q^{2j} b^{2j}K_U(\ell^j r)$，其中 $q<1$，常数与 $j,r$ 无关。换成 $N_U$ 再取 $j$ 充分大即矛盾。结合[角点稿](corner.md)的紧性论证得 (3)。

若 (1) 有 $a_->0$，则不需要 (2)。确实，(5)、(6) 在前面已独立得到。此时 $S$ 在原点向所有方向都有趋于该方向的支撑点，故 (6) 直接给 (14)，可跳过 (8)–(13)。相同条件也可放宽为在较小侧有一列支撑点从严格内锥趋于原点，用以迫使法向导数不大于零即可。

本稿没有排除没有任何近似跳跃点的有界窗或奇异测度，亦未证明有跳跃窗的全形状一致间隙。
