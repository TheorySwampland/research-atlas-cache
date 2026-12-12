# 保持边际的对角配分差与全网格选择

本文各节可分开使用。最大值的匹配幂只用 (1)–(12)。固定两份边际的下界另用[局部复原中的非线性磁系数](rigidity.md)，详见 (13)–(26)。后面的 (27)–(28) 给出共同高斯报告，(29)–(31) 改用三个最优值，[末节](#一次白噪声报告的亲和度)则只看普通白噪声观测。

取[题面高斯窗方差一的格胞场](../entropy/mismatch.md)
$$
        X_R(x)=R^3 b_R \sigma_{\lfloor Rx\rfloor},\qquad
        R^6b_R^2\asymp 1/q(R).
$$
其中 $q(r)=G(0,\lfloor r\rfloor e_1)$，$b_R$ 是原格高斯窗自旋和的标准差的倒数。用 $\psi$ 记该窗，$\mathcal K$ 为全部正实半径的磁场切线律。使用[全尺度平方泡](../higher/bootstrap.md)、[另一端严格幂](../rigidity/upper.md)、[双层压力](../core/bilayer.md)及[全矩核强收敛](../entropy/mismatch.md)。固定
$$
          \tfrac12<a\le b<\tfrac34,\qquad
       c(r/R)^b\le\sqrt{q(R)/q(r)}\le C(r/R)^a
                                      \quad(1\le r\le R).             \tag{1}
$$

## 只在一枚固定盒内缩放正核

固定 $D=(-1,1)^3$。记 $\mu_R$ 为 $X_R|_D$ 的律，$B(x,y)=\int_D x y$。对 $\lambda>0$ 与任意两张网格 $R,S$，用
$$
        Z_\lambda(\alpha,\beta)
            =\iint e^{\lambda B(x,y)}\,d\alpha(x)\,d\beta(y)
$$
表示两个有限测度的接触配分。对严格正的有限核 $e^{\lambda B}$ 做 Sinkhorn 缩放，选
$$
       d\alpha=F\,d\mu_R,\qquad d\beta=H\,d\mu_S,\qquad
       d\pi=e^{\lambda B}d\alpha\,d\beta                              \tag{2}
$$
使 $\pi$ 的边际恰为 $\mu_R,\mu_S$，并令 $\alpha,\beta$ 总质量相等。与[高斯观测的缩放](../higher/sinkhorn.md)相比，此处直接用两份自旋场，核内积按格胞实际交叠计算。所有量均由有限表指定。定义
$$
 \begin{aligned}
    \Delta_\lambda(R,S)
        &=\tfrac12\log\!\big[Z_\lambda(\alpha,\alpha)
                               Z_\lambda(\beta,\beta)\big],\\
    M_\lambda&=\limsup_{\min(R,S)\to\infty}\Delta_\lambda(R,S),\\
    P_\lambda&=\limsup_{R\to\infty}\log Z_\lambda(\mu_R,\mu_R).
 \end{aligned}                                                       \tag{3}
$$
$Z_\lambda(\alpha,\beta)=1$，核正定使 $\Delta_\lambda\ge0$。$P_\lambda$ 只用未缩放的单网格双层配分。先在固定 $\lambda$ 下取网格极限。

**定理。** 若全网格极限唯一，则每个固定 $\lambda$ 都有 $M_\lambda=0$。若极限不唯一，则存在与 $\lambda$ 无关的 $c,C>0$，对所有充分大的 $\lambda$ 有
$$
  \boxed{\quad
       c\lambda^{3/(3-2a)}\le c' P_\lambda
                     \le M_\lambda\le C P_\lambda
                     \le C'\lambda^{3/(3-2b)} .
  \quad}                                                             \tag{4}
$$
故以下任一条件都等价于全网格唯一性，
$$
              \liminf_{\lambda\to\infty} M_\lambda/P_\lambda=0,
       \qquad \liminf_{\lambda\to\infty}
                   M_\lambda/\lambda^{3/(3-2a)}=0 .                 \tag{5}
$$
这给强耦合中的数量级判据。最大值中的两条切线可随强度变化。对固定两条在 $D$ 内不同的切线，末节还给出 $\lambda\log\lambda$ 的下界。本文未证 (5) 的任一左侧为零。

## 缩放的有界性和切线极限

(2) 可在有限边际上极小化相对熵减 $\lambda E_\pi B$ 得到。独立律处处正，向独立律小幅移动排除极小点的零项。行列两个约束的首变分给 (2)，严格凸给唯一性，正核使因子仅有互逆常数的自由度。记共同总质量为 $m$。两边际各自翻号不变，故同时翻号后由唯一性，$F,H$ 都是偶函数。于是
$$
 \begin{aligned}
       1/F(x)&=\int \cosh(\lambda B(x,y))\,d\beta(y)\ge m,\\
       1/H(y)&\ge m,\qquad
       1\le m^{2/3} Z_{3\lambda}(\mu_R,\mu_S)^{1/3}.
 \end{aligned}                                                       \tag{6}
$$
末步用 Hölder 及 $\int F^{3/2}\,d\mu_R\le m^{1/2}$，另一项相同。由 $e^{\lambda B}$ 各次幂的张量展开，交叉配分至多为同侧两个配分的几何平均。[同层压力上盖](../core/selection.md)与全尺度泡界给出固定 $\lambda$ 下的统一上盖，故 $m\in[c_\lambda,1]$ 且 $F,H\le C_\lambda$。尤其
$$
                       M_\lambda\le P_\lambda+P_{3\lambda}.          \tag{7}
$$

若两张网格分别趋于切线 $\mu,\nu$，下文在固定盒中仍以同一字母表示限制律。则 (2) 及其三个配分都收敛到仅由 $\mu,\nu$ 决定的对应量，差记作 $\Delta_\lambda(\mu,\nu)$。具体证明如下。

取 $L^2(D)$ 的实光滑紧支标准正交基 $(e_j)$。对独立样本定义 $B$ 为 $B_n=\sum_{j\le n}x(e_j)y(e_j)$ 的均方极限。若 $C_X,C_Y$ 为两边际协方差算子，$P_n$ 为对应投影，则截断余项二阶矩至多为
$$
                  \|(I-P_n)C_X\|_{\rm HS}\,\|(I-P_n)C_Y\|_{\rm HS}.
$$
这由两份独立和 Cauchy 得到。[二点核的强收敛](../entropy/mismatch.md)使余项在选定两列上统一趋零。由 (6)，在 $\alpha,\beta$ 的任意同侧或异侧乘积下仍有同样的统一逼近，费用多一个固定倍数。

抽一条子列令 $\alpha,\beta$ 弱收敛，极限分别由 $C_\lambda\mu,C_\lambda\nu$ 支配。固定 $n$ 后的有界连续柱测试可直接取极限；先给 $e^{\lambda B}$ 作有界 Lipschitz 截断再用 $B_n$，最后用 $2\lambda$ 的配分上盖去掉截断。故极限仍满足 (2) 的两个边际条件。同侧配分的收敛同理。极限密度 $F,H$ 几乎处处为正，且 $\log F,\log H$ 各自可积。确实，$1/F$ 由 $\int e^{\lambda B}d\beta$ 给出，对 $\mu$ 的积分有限，另一侧同样。若有两份极限，联合密度之比的对数为两项单边函数之和，对两份联合律的积分相同。因此两向相对熵之和为零，两联合律相同，总质量规范再给出 $\alpha,\beta$ 唯一。

特别地若 $\mu=\nu$，交换对称性给 $\alpha=\beta$，故 $\Delta_\lambda(\mu,\mu)=0$。原场紧性证明唯一性蕴涵 $M_\lambda=0$。此外 (3) 的两项上极限恰为相应切线量的最大值，因任意两条切线可分别实现。

## 按观测维数计价的差场上界

在 (2) 的耦合下令 $U=X-Y$。对任意有限网格与实 $v\in L^2(D)$，
$$
             E_\pi e^{U(v)}\le
             \exp\{\Delta_\lambda+\|v\|_2^2/(2\lambda)\}.           \tag{8}
$$
在两套格胞的共同细化空间中，把 $e^{\lambda\|x\|^2/2}$ 吸收到 $d\alpha$，在 $d\beta$ 也如此做。余下交叉核是 $e^{-\lambda\|x-y\|^2/2}$。加上 $v$ 的源后配方，将该核平移 $v/\lambda$，提出 $e^{\|v\|^2/(2\lambda)}$。若 $v$ 不在有限维空间，先正交投影即可。平移只给 Fourier 积分添加模一相位，Cauchy 将其上盖于两个未移位自配分的几何平均，恰为 $e^{\Delta_\lambda}$。取有限网格极限得切线版本，先对光滑测试用非负截断，再用二点算子有界性作 $L^2$ 逼近。

令 $T:L^2(D)\to\mathscr H$ 为实 Hilbert–Schmidt 算子。则
$$
      \boxed{\quad
         E_\pi\|T U\|^2
             \le \frac{C}{\lambda}
                     \big(\Delta_\lambda\|T\|_{\rm op}^2+\|T\|_{\rm HS}^2\big).
       \quad}                                                        \tag{9}
$$
这里 $TU$ 由各个对偶坐标给出。缩放至 $\|T\|_{\rm op}=1$，先截到有限秩。在 (8) 中取 $v=\sqrt{\lambda/2}\,T^*W$，$W$ 为输出空间的标准高斯。平均后左侧为 $E_\pi e^{\lambda\|TU\|^2/4}$，右侧至多 $e^{\Delta_\lambda+C\|T\|_{\rm HS}^2}$，由奇异值平方的和控制高斯行列式。Jensen 后再令秩趋无穷即得 (9)。若固定两条切线在某列 $\lambda\to\infty$ 上有 $\Delta_\lambda=O(\lambda)$，可先抽联合律极限，再对任意秩的正交投影用 (9)，得极限差在 $L^2(D)$ 内。由[局部复原](rigidity.md)两场相同。下面的最大值结论不需要复原定理。

## 选取强耦合对应的物理宽度

对全空间方差归一切线 $\rho$ 写
$$
 a_\rho(h)=\|h^{-3}X_\rho(\psi(\cdot/h))\|_2,\qquad
 A(h)=\max_{\rho\in\mathcal K}a_\rho(h).
$$
按题面单位，$a_\rho(1)=1$。紧性、一致二阶半范数及矩一致可积性保证 $A$ 在正半轴连续。若某列宽度趋于 $\rho$，固定 $0<h\le1$ 时，由[格胞与格点的测试比较](../../20261211-critical-magnetic-path/paper/field.tex)及正窗上下盖，
$$
             a_\rho(h)^2\asymp q(hR)/q(R)
$$
在该列充分大时成立，比较常数独立于 $h,\rho$。也可直接把格胞场 $X_R(h\,\cdot)$ 与 $X_{hR}$ 比较，两者只差确定的方差规范。因此 $c h^{-a}\le A(h)\le C h^{-b}$。将 $h^{-3}X_\rho(f(\cdot/h))$ 除以 $a_\rho(h)$ 得到的场律记为 $T_h\rho$，它在 $\mathcal K$ 上有逆 $T_{1/h}$，仍由原半径乘以相应倍率得到。

固定大常数 $L$，每个充分大的 $\lambda$ 可取 $0<h<1$ 满足
$$
                       \lambda h^3 A(h)^2=L.                         \tag{10}
$$
任意这样的选取都有 $h\to0$。此时
$$
                        c_L h^{-3}\le P_\lambda
                                \le P_{3\lambda}\le C_L h^{-3}.      \tag{11}
$$
确实，在趋于 $\rho$ 的一列上，强度 $3\lambda$ 的整胞竖键为 $s=3\lambda R^3 b_R^2$。令 $u_r=\sum_{|z|_\infty\le r}G(0,z)$，$r=\lfloor hR\rfloor$，则 $s u_r\lesssim L$。需要时把 $s$ 增至固定倍 $1/u_r$。按[双层压力与平铺](../core/bilayer.md)以及 $B_r\asymp u_r^2/r^3$，固定物理盒上的对数配分至多为 $C_L R^3/r^3$。这一操作只在同侧配分使用，以 GKS 补全盒边缘的格胞。

下界取实现 $A(h)$ 的切线，此时 $\lambda R^3 b_R^2 u_r\asymp L$。在物理盒内放置 $c h^{-3}$ 枚不交的边长 $r$ 格盒。每盒的两层乘积和的二阶矩至少为 $c r^6 q(r)^2$，由两份独立和原二点下界。单盒对数配分由翻号和二阶项下盖于正数 $c_L$。这些正竖键指数的期望由 GKS 至少为各盒期望之积，证明 (11)。

## 伸缩逆像与铺窗

若 $\mathcal K$ 不止一个元素，取其任一相容度量下的直径 $d>0$。存在有限组实光滑紧支窗 $f_i$ 与 $\eta>0$，使任何距离至少 $d/2$ 的两条切线 $\rho',\theta'$，任何联合律及 $0\le z\le1$ 都满足
$$
           \sum_i E|X_{\rho'}(f_i)-z X_{\theta'}(f_i)|^2\ge\eta.     \tag{12}
$$
这可对两条切线的任一顺序使用。否则沿可数稠密窗列取到极限，所有窗的联合律都会相差同一个因子 $z$。由题面高斯参考窗的方差一，必有 $z=1$，与距离下界矛盾。这里用到可数紧支窗决定场律和两边际的紧性。

取 $\rho$ 使 $a_\rho(h)=A(h)$，再取 $\theta'$ 使之与 $\rho'=T_h\rho$ 相距至少 $d/2$。令 $\theta=T_{1/h}\theta'$。由于 $a_\theta(h)\le A(h)$，在 $D$ 内任一共同平移后，$h^{-3}f_i((\cdot-x)/h)$ 上的差场读数平方和期望至少为 $\eta A(h)^2$，其中所有窗须留在 $D$ 内。若联合律只定义在 $D$ 上，(12) 直接用各窗构成的有限维边际即可。也可用两边各自的正则条件核补全空间。这里只用两层各自的平移不变性。

在 $D$ 内选取 $c h^{-3}$ 个中心，使不同中心对应的整组缩放窗支撑互不相交。用所有 $h^{-3/2}f_i((\cdot-x)/h)$ 作一组分析算子 $T$，则 $\|T\|_{\rm op}\le C$，$\|T\|_{\rm HS}^2\le C h^{-3}$。将 (9) 用于这对切线的 (2)，得到
$$
                   c\eta A(h)^2
                   \le \frac C\lambda(M_\lambda+h^{-3}).
$$
先固定足够大的 $L$，由 (10) 吸收右端的 $h^{-3}$ 项，便有 $M_\lambda\gtrsim h^{-3}$。再用 (7)、(11) 得匹配的上界。由 $c h^{-a}\le A(h)\le C h^{-b}$，有
$$
              c_L\lambda^{3/(3-2a)}\le h^{-3}
                          \le C_L\lambda^{3/(3-2b)}.
$$
至此证明 (4)–(5)。

## 对同一对切线的多频带下界

现固定 $\mu,\nu\in\mathcal K$，假定两者在 $D$ 内的限制律不同。则有依赖于这两条切线的 $c_{\mu,\nu}>0$，使所有充分大的 $\lambda$ 满足
$$
                      \Delta_\lambda(\mu,\nu)
                              \ge c_{\mu,\nu}\lambda\log\lambda .    \tag{13}
$$
本节另用[非线性磁投影](rigidity.md)中的三近一远四点下界。若在 $D$ 内一条律恰为另一条乘常数 $z$，则由翻号对称可取 $z>0,\ z\ne1$。对任意固定非负小窗，比较两边 $h$ 宽平移窗的标准差即给 $c_z h^{-2a}$ 的平方误差下界。按上一节铺窗，取 $h=C_z\lambda^{-1/(3-2a)}$，甚至得到 $\Delta_\lambda(\mu,\nu)\ge c'_z\lambda^{3/(3-2a)}$。

以下设两条限制律不成比例。取[局部复原稿](rigidity.md)的磨光核 $\phi$、奇函数 $F_0(s)=\sin(\tau s)$，$\tau>0$ 固定充分小。以下 $X,Y$ 服从这两份边际，联合律为 (2) 的极限。用 $h=2^{-j}$，$X_h=X*\phi_h$，$A_j=E|X_h(0)|\gtrsim 2^{aj}$。位置只取距边界有固定余量处，定义
$$
       b_j=E F_0'(X_h/A_j),\qquad R_j=F_0'(X_h/A_j)-b_j .
$$
则 $R_j$ 一致有界。对固定光滑紧支测试 $f$，有
$$
 \begin{aligned}
     \|[A_j F_0(X_h/A_j)-c_j X]\!(f)\|_2&\le C_f 2^{-\eta j},
                           &c_j-b_j&\ge c_*>0,\\
     \|[A_j F_0(Y_h/A_j)-c'_j Y]\!(f)\|_2&\le C_f 2^{-\eta j}.
 \end{aligned}                                                       \tag{14}
$$
第一式含系数下界由上述复原稿。第二式仍用 $X$ 的单位 $A_j$，只需要其函数为奇函数且 $|A_j F_0(v/A_j)|\le\tau|v|$。故[局部读数的零磁系数余项](local.md)直接给出某个有界 $c'_j$ 与所述的正幂，没有使用两份近点方差相等。各式可在任意固定有限组窗上使用同一系数，先对每个 $j$ 取原格投影再取子列即可。另有
$$
              |E R_j(x)R_j(y)|
                  \le C\min\{1,(h/|x-y|)^{4a}\},                  \tag{15}
$$
由[复原稿的偶图样双缓冲估计](rigidity.md)得到。

由于 $c_j-b_j\ge c_*$，按 (12) 的紧性论证，对 $D$ 内不成比例的这两份律有固定有限组实测试 $f_i$ 和 $\eta_0>0$ 满足
$$
    \sum_i E |(c_j-b_j)X(f_i)-(c'_j-b_j)Y(f_i)|\ge\eta_0
$$
对任意耦合和任意 $j$ 成立。这里系数比在固定紧区间。取 $U=X-Y$。用 (14)，Taylor 展开 $F_0$ 的差，并以 $U_h(f_i)$ 替换 $U(f_i)$，得
$$
   \eta_0\le \sum_i E\left|\int f_i R_j U_h\right|
      + C\left(2^{-\eta j}+2^{-j}
                    +A_j^{-1} E\int_{D_0}|U_h|^2\right) .           \tag{16}
$$
其中 $D_0\Subset D$ 是覆盖测试支撑的固定内区，换窗误差由二点算子上盖支付。

置 $J=\lfloor\log_2\lambda/3\rfloor$，$L=\Delta_\lambda(\mu,\nu)/\lambda$。若 $L>J$ 已足够，否则 (9) 用于 $D_0$ 上的磨光给
$$
                 E\int_{D_0}|U_h|^2\le C(L+2^{3j}/\lambda).
$$
因此 (16) 的最后括号对 $J/2\le j\le J$ 一致趋零。

在包含 $\overline D$ 的大固定环面上，分别用 $P_0,P_1,\ldots$ 表示频率模小于二及 $2^k\le |n|<2^{k+1}$（$k\ge1$）的正交投影。取光滑截断 $\zeta$ 在 $D_0$ 的邻域恒为一，支在 $D$ 内。令
$$
                        e_k=E\|P_k(\zeta U)\|_2^2 .
$$
由 (9)，$\sum_{k\le J}e_k\le C(L+1)$，任一 $k>J$ 有 $e_k\le C(L+2^{3(k-J)})$。对每个 $i$，由 (15)，
$$
                 E\|P_k(f_iR_j)\|_2^2\le C 2^{-4a(j-k)}
                              \qquad(k\le j).                      \tag{17}
$$
确实，可先上盖于在该带等于一的光滑频率截止所给二次型，其核绝对值至多 $C_N2^{3k}(1+2^k|x-y|)^{-N}$，环面周期取足够大。用 (15) 及 $4a<3$ 积分得 (17)。其余 $k$ 用一致有界性即可。

将 $U_h$ 写成 $\zeta U$ 在环面上的卷积，这在 $f_i$ 的支撑成立。每带取 Cauchy，对 $k>j$ 用 $\widehat\phi$ 的任意阶衰减，得到
$$
           E\left|\int f_i R_j U_h\right|
          \le C\left[
           \sum_{k\le j} 2^{-2a(j-k)}\sqrt{e_k}
                       +\sum_{k>j} 2^{-4(k-j)}\sqrt{e_k}
             \right].                                               \tag{18}
$$
把 (16) 在 $J/2\le j\le J$ 上求和。$k\le J$ 的总和由几何级数和 Cauchy 至多为 $C\sqrt{J(L+1)}$。$k>J$ 的总和至多为 $C\sqrt{L+1}$，因为 $4>3/2$。故 $c J\le C\sqrt{J(L+1)}$，这证明 (13)。这一步没有把某一对切线在一次缩放后仍然分离作为前提。

## 固定两条切线时的进一步增长

还可把 (13) 加强到
$$
    \boxed{\quad \Delta_\lambda(\mu,\nu)
                 \ge \lambda\exp\{c(\log\log\lambda)^2\} .\quad}    \tag{19}
$$
这里仍只假设两条限制律不同，$\lambda$ 要取得充分大。此界超过 $\lambda$ 乘任意固定次对数幂。证明给出同一对样本上的递归，且不要求它们的两条缩放轨道保持固定距离。

保留上一节的 $J,L$，置 $\mathscr L=1+L$。取 $\zeta\in C_c^\infty(D)$ 使 $\zeta X,\zeta Y$ 的律不同。将 $U$ 切断到大环面上，写 $H=\zeta U,\ e_l=E\|P_l H\|_2^2,\ E_m=\sum_{l\le m} e_l$。本节 $H$ 表示场，前文的缩放因子不再出现。对某个固定 $m_0$ 和所有 $m\ge m_0$，
$$
               0<c_0\le E_m\le C(\mathscr L+2^{3(m-J)}).          \tag{20}
$$
下界因有限多个 Fourier 坐标已能区分两份律，上界用 (9)。下文 $\|\cdot\|_{2,\Omega}$ 表示先取空间二次范数，再取概率二次范数。还会使用 (9) 的四阶版
$$
          (E\|TU\|^4)^{1/2}
              \le (C/\lambda)
                   (\mathscr L\lambda\|T\|_{\rm op}^2+\|T\|_{\rm HS}^2).
                                                                        \tag{21}
$$
由 (9) 证明中的指数矩，从阈值 $C(\Delta_\lambda+\|T\|_{\rm HS}^2+1)/\lambda$ 起积分指数尾即可，先取 $\|T\|_{\rm op}=1$。故 $m\le J$ 时投到第 $m$ 带，或用宽 $2^{-m}$ 的磨光在固定内区读取，(21) 的右侧至多为 $C\mathscr L$。

**低频传到一个高频带。** 某些固定 $0<\theta,\alpha,\beta<1$ 使得，当 $j\le J$ 充分大且 $\mathscr L\le 2^{\beta j}$ 时，
$$
 E_{\lfloor\theta j\rfloor}
   \le C 2^{-\alpha j}
     + C\sum_{l\le j}2^{-\alpha(j-l)}e_l
     + C\sum_{l>j}2^{-4(l-j)}e_l .                                  \tag{22}
$$
先将 (14)–(16) 用于低频投影。取光滑内截断 $\omega$，在 $\zeta$ 支撑的固定邻域恒为一，记 $r_j=\omega R_j$，$h=2^{-j}$。对足够小的 $\theta,\beta$，$k=\lfloor\theta j\rfloor$，
$$
  \big\|P_{\le k}\big[(c_j-b_j)H
                 - r_j(\phi_h*H)\big]\big\|_{2,\Omega}
                            \le C2^{-c j}.                           \tag{23}
$$
以下核实绝对误差，特别是两份投影系数的接近。

(14) 的余项上界在任意固定内紧集内可取 $C\|f\|_\infty 2^{-\eta j}$，来自[局部读数](local.md)的可积协方差上盖。将 (14) 的两个余项分别在任一固定小内区再按宽 $w=2^{-\lfloor\kappa j\rfloor}$ 磨光。取 $0<3\kappa<\eta$。两余项的 $\|\cdot\|_{2,\Omega}$ 至多为 $C w^{-3}2^{-\eta j}$。两项非线性读数之差的同一范数至多为 $C\sqrt{\mathscr L}$，由 Lipschitz 和 (21)；$X_w-Y_w$ 亦然。由 $\|Y_w\|_{2,\Omega}\gtrsim w^{-a}$ 得
$$
               |c_j-c'_j|\le C w^a(\sqrt{\mathscr L}+1).
$$
先使 $\beta$ 充分小，再使 $\theta$ 充分小，这一系数乘 $\|P_{\le k}(\zeta Y)\|_{2,\Omega}\le C2^{3k/2}$ 仍为指数小量。对 (14) 本身乘 $\zeta$ 后逐 Fourier 系数使用，低频总误差至多为 $C 2^{3k/2-\eta j}$。Taylor 余项在空间一次范数中至多为 $C A_j^{-1}\int_{\mathrm{supp}\,\zeta}|U_h|^2$，故投到低频后的 $\|\cdot\|_{2,\Omega}$ 至多为 $C 2^{3k/2-aj}\mathscr L$，用 (21)。将 $\zeta U_h$ 改为 $\phi_h*H$ 的交换误差在 $\|\cdot\|_{2,\Omega}$ 为 $O(2^{-(1-b)j})$，因为 $\zeta$ 的变动至多为 $Ch$，两份边际的二点非负且磨光均方根至多为 $C 2^{b j}$。最后低频内以 $H$ 代替 $\phi_h*H$ 的误差至多为 $C 2^{k-j}\sqrt{\mathscr L}$。合并得 (23)。

**有界乘子的局部平均。** 为证明 (22)，须把 (17) 加强到允许测试函数随样本选择。固定小 $\delta>0$，进一步取 $\theta<\delta/8$。记 $S_l$ 为光滑频率截断，等于一于 $|n|\le 2^{l+3}$，等于零于 $|n|\ge2^{l+4}$，用同一光滑形状缩放。则对 $\delta j\le l\le j$，除去概率至多 $C\exp(-2^{c j})$ 的例外，
$$
    \sup_{B}\frac1{|B|}\int_B |S_l r_j|^2
                                \le C 2^{-\alpha_0(j-l)} .          \tag{24}
$$
上确界取环面中边长与 $2^{-k}$ 可比的一套规则分块。这里 $\alpha_0>0$ 可依赖 $\delta$。

为证，用 $S_l$ 的快速衰减卷积核，只保留距离
$$
               s=2^{-l+\lfloor(l-k)/4\rfloor}
$$
以内部分。舍去的部分在函数上确界范数中至多为 $C_N2^{-N(l-k)}$，任意固定 $N$ 均可。由 (15) 和核的绝对值积分，保留部分在每个点的平方均值至多为 $C2^{-4a(j-l)}$。将 $B$ 按边长可比于 $s$ 的小立方分组，每个小立方上保留部分的平方平均为有界非负量，只读该小立方的固定倍缓冲内的场，因 $h\le s$。涉及 $\omega$ 的小立方都离环面边界和 $D$ 边界有固定余量，未涉及的项直接为零。

给这些小立方着固定有限种颜色，使同色小立方的较大固定倍缓冲彼此分离。退回实现 $X$ 的原格列，固定 $j,k,l$ 后取足够细的网格。在给定同色全部较大缓冲外的自旋后，这一色的各项条件独立，而且条件均值至多为未条件均值的固定倍数。后一条直接由[任意图样的密度比较](../fk/mixing.md)对局部非负量积分得到。可用小立方的 $10$ 倍和 $100$ 倍作两层缓冲，常数倍需要时再增大。原格未条件均值收敛到上述平方均值的空间平均，因为固定尺度只用平滑读数及有界连续函数。因此对每个固定 $j,k,l$ 取充分细的网格，条件均值至多为 $C2^{-4a(j-l)}$，$C$ 统一。

每个 $B$ 有 $\asymp (2^{-k}/s)^3\gtrsim 2^{9(l-k)/4}$ 个小立方。对每一色给定外部后用 Hoeffding，再合并各色，以 $C2^{-\alpha_0(j-l)}$ 作阈值，失败概率至多为
$$
                 C\exp[-c\,2^{9(l-k)/4-2\alpha_0(j-l)}] .
$$
取 $\alpha_0$ 足够小，使上式在 $l\ge\delta j$ 时为双指数小。对 $O(2^{3k})$ 个 $B$ 作并集界。固定指标的各个被测量是有限组连续磨光泛函的有界积分，取原格极限保留严格超阈值事件的概率上盖。这证明 (24)。此处不要求两份联合法则的任何条件混合，全部条件化只对第一层的边际做。

**乘积估计。** 令 $u_l=\phi_h*P_l H$。$l>j$ 时有 $\|u_l\|_{2,\Omega}\le C2^{-4(l-j)}\sqrt{e_l}$。对 $l\le j$，在 $P_{\le k}(r_j u_l)$ 中可将 $r_j$ 换成 $S_{\max(k,l)}r_j$，由频率支撑。若 $l<\delta j$，用从一次范数到二次范数的投影界和 Cauchy，
$$
 \begin{aligned}
   E\|P_{\le k}(r_j u_l)\|_2^2
     &\le C 2^{3k}
       (E\|S_{\max(k,l)}r_j\|_2^4)^{1/2}
       (E\|u_l\|_2^4)^{1/2}\\
     &\le C 2^{3k-2a(1-\delta)j}\mathscr L .
 \end{aligned}
$$
用到了 (17) 的光滑截断版、截断乘子的一致有界性与 (21)。取 $\theta,\beta$ 足够小使此项指数小。

若 $\delta j\le l\le j$，对任一频率至多 $2^{k+1}$ 的函数 $v$ 有
$$
              \sum_B |B|\,\sup_{x\in B}|v(x)|^2
                              \le C\|v\|_2^2 .
$$
把 $v$ 写成光滑低频核与自身的卷积，用 Cauchy 和该核的快速衰减即可。于是 (24) 的好事件上，$\|(S_l r_j)v\|_2\le C 2^{-\alpha_0(j-l)/2}\|v\|_2$。以 $v$ 作对偶测试，给
$$
        \|P_{\le k}(r_j u_l)\|_2
                \le C 2^{-\alpha_0(j-l)/2}\|u_l\|_2 .
$$
坏事件直接用 $C\|u_l\|_2$，以 (21) 和双指数概率上盖支付。三种频段取 $\|\cdot\|_{2,\Omega}$ 后相加，平方时为两条几何级数各保留一半指数。与 (23) 合并，且 $c_j-b_j\ge c_*$，即得 (22)。

**递归。** 对 $m\le J$ 且 $m\ge C_0(1+\log\mathscr L)$，把 (22) 在 $m/2\le j\le 3m/4$ 上求和。$l\le m$ 的贡献至多 $C E_m$。$l>m$ 的贡献由 (20) 至多为 $C 2^{-m}(\mathscr L+1)$，因为 $4>3$。取 $C_0$ 充分大使 (22) 的前提和 (20) 的下界在相应指标都成立，便得
$$
                       E_m\ge c m E_{\lfloor\theta m/2\rfloor}.       \tag{25}
$$
若 $\log\mathscr L\ge J^{1/3}$ 已有 (19)。否则从 $m=J$ 开始迭代 (25)，直到首次低于 $\sqrt J$。至少有 $c_\theta\log J$ 步，每一步给出不小于 $c\sqrt J$ 的因子，末项仍有 (20) 的正下界。于是
$$
                 C\mathscr L\ge E_J\ge \exp(c'(\log J)^2).
$$
这证明 (19)。递归中的低频半径是指数指标的固定比例，因此本节的固定对下界还没有给出 $\lambda^{1+\eta}$。选择最大对时 (4) 的严格幂不受此限制。

## 对同一对样本的推论

上述递归还有一条不必使用接触配分的结论。任取两条切线的任意耦合，允许两条律相同。若在某个开区 $O$ 内差场 $U=X-Y$ 局部满足
$$
            \sum_{l\ge0}(1+l)^{-p}\|P_l(\zeta U)\|_2^2<\infty       \tag{26}
$$
对每个光滑紧支 $\zeta$ 及某个有限的 $p\ge0$ 成立，则在该事件上几乎必然有 $X=Y$ 于 $O$。这是频率模的对数权，因第 $l$ 带的真实频率为 $2^l$ 量级。该结论允许在 [局部复原](rigidity.md) 中的函数误差以外再考虑某些没有函数代表的分布。

确实，若有正概率反例，可取一对固定内截断 $\zeta,\zeta_1$，$\zeta_1=1$ 于 $\zeta$ 支撑的固定邻域，固定整数 $p$ 和有限常数 $M$，使反例的正概率子事件上 $\zeta U\ne0$ 且这两份 (26) 的左侧至多为 $M$。只用可数个穷竭截断即可。以后在此子事件上作条件平均。于是 $E_m$ 有正下界（充分大 $m$），又有 $e_l\le M(1+l)^p$。$U$ 在 $\zeta$ 邻域内宽 $2^{-j}$ 的磨光二次范数逐份记录至多为 $C_M(1+j)^{p/2}$，由 $\zeta_1 U$ 的带分解与快速衰减可得。

投影系数的标定、(14)、(15)、(17) 及 (24) 的失败概率仍可在原边际律下验证，再按条件事件概率的倒数支付上界。标定 $c_j-c'_j$ 所需的 $\|Y_w\|_{2,\Omega}\gtrsim w^{-a}$ 下界在条件平均中也保留。事实上[局部复原稿的空间自平均 (3)](rigidity.md)使 $\int \rho |Y_w|/E_{\rm orig}|Y_w(0)|\to1$ 几乎必然，对内区非负光滑概率窗 $\rho$ 用 Fatou 和 Cauchy 即可。故 (22) 的证明对所有充分大 $j$ 成立，(21) 用上述逐份记录的多项式上盖代替。求和得到 (25) 时，$l>m$ 由 $\sum_{l>m}2^{-4(l-3m/4)}(1+l)^p=O_p(2^{-m}(1+m)^p)$ 支付。迭代 (25) 与多项式上盖矛盾。

## 一份共同报告与两边的估计误差

(2) 还给出一份不更换边际的高斯观测。先按 $\pi$ 抽 $X,Y$，再取独立白噪声 $W_0$，报告
$$
                     W=\sqrt\lambda(X+Y)+W_0 .
$$
先在有限格胞空间中，定义白噪声 $\gamma$ 下两个报告密度
$$
 \begin{aligned}
  A(w)&=\int e^{\sqrt\lambda\langle w,x\rangle-\lambda\|x\|^2/2}\,d\alpha(x),\\
  B_1(w)&=\int e^{\sqrt\lambda\langle w,y\rangle-\lambda\|y\|^2/2}\,d\beta(y).
 \end{aligned}
$$
这两个密度的积分都是 $m$。给定报告，$X,Y$ 条件独立，分别按各自被积式归一化取样，且报告本身的律 $r$ 满足
$$
       dr=A B_1\,d\gamma,\qquad
       e^{2\Delta_\lambda}
           =E_r[A/B_1]\,E_r[B_1/A] .                              \tag{27}
$$
确实，报告条件高斯密度里的交叉项 $-\lambda B(x,y)$ 恰好抵消 (2) 的正项。另由高斯积分，$A,B_1$ 的平方积分正是 (3) 中两项对角配分。因此对任意 $f\in L^2(D)$，
$$
 E\left[\operatorname{Var}(X(f)\mid W)
         +\operatorname{Var}(Y(f)\mid W)\right]
                 \le \|f\|_2^2/\lambda .                            \tag{28}
$$
条件独立使左边等于和场的平均条件方差，用 $W(f)/\sqrt\lambda$ 直接估计和场即得。两个边际在整份报告下的平均预测误差同时受控。

(27)–(28) 也对任一固定 $\lambda$ 的切线耦合成立，此时 $A,B_1$ 应理解为 $\sqrt\lambda X+W_0,\sqrt\lambda Y+W_0$ 按有限测度 $\alpha,\beta$ 取样所得的密度，避免直接取广义场的平方范数。为核实此事，用有限个光滑坐标投影报告，在有限网格下也把信号投到这些坐标。对各自有限测度的独立双份信号，其报告投影密度的平方积分等于带投影的对角配分。更方便的是用各阶 Hermite 系数直接取极限。第 $n$ 阶系数为 $\lambda^{n/2}\int x^{\otimes n}d\alpha(x)/n!$，其在 $L^2(D^n)$ 中的强收敛可由下述尾部估计得到。令 $P$ 为前若干光滑坐标的正交投影，对 $n$ 重张量中的第一份施 $I-P$，所得系数核的平方范数不含常数时为
$$
          \iint \langle (I-P)x,x'\rangle
                      B(x,x')^{n-1}\,d\alpha(x)\,d\alpha(x').
$$
因 $\alpha\le C_\lambda\mu_R$，取 Cauchy 后，由前面的 Hilbert–Schmidt 逼近和任意阶交叠矩上盖，此式随投影扩大而一致趋零。其它张量因子同样。固定投影内的矩已由弱收敛和一致矩上盖确定。高阶 Hermite 尾用 $2\lambda$ 的未缩放配分和 (6) 上盖。因此 $A,B_1$ 沿原网格列在 $L^2(\gamma)$ 强收敛。

给 $\alpha,\beta$ 分别乘任意有界连续柱函数后，同一论证仍成立，允许有号权。将对应两项报告密度相乘，即可对给定报告的两份信号条件独立式取极限，因原耦合的有限个报告坐标也直接弱收敛。用可数生成族和单调类得到全报告的条件独立性及 (28)。为在 (27) 中取比值，还需两个密度为正。原边际的报告密度几乎处处正，见[错配报告的固定盒估计](../entropy/mismatch.md)。因 $\alpha,\beta$ 分别与对应原边际等价，加同一份独立噪声后等价性保留。故 (27) 原式仍成立。

此处已读的是两层**和场**的全盒报告。它没有说明只读第一层的局部报告就能恢复第二层。后者是[局部预测判据](../higher/sinkhorn.md)中另外的要求。

## 直接用带熵惩罚的最优值

定义通常的熵正则化最优输运读数
$$
 \begin{aligned}
 S_\lambda(\mu,\nu)
       &=\sup_{\pi\text{ 具有给定两边际}}
           \{\lambda E_\pi B-\mathsf D(\pi\Vert\mu\otimes\nu)\},\\
 d_\lambda(\mu,\nu)
       &=\tfrac12 S_\lambda(\mu,\mu)+\tfrac12 S_\lambda(\nu,\nu)
                                     - S_\lambda(\mu,\nu).
 \end{aligned}                                                       \tag{29}
$$
有限格上第二式即二次费用 $\lambda\|x-y\|^2/2$ 的 Sinkhorn divergence，因两个单边平方项抵消。切线上第一式只取具有有限相对熵的耦合；$B$ 在独立律下定义，其任意阶绝对指数矩有限，故每个候选下可积。

**结论。** (4)–(5) 中的 $M_\lambda$ 可完全换成
$$
       M_\lambda^{\rm ent}
            =\limsup_{\min(R,S)\to\infty}d_\lambda(\mu_R,\mu_S).
$$
固定对的 (13)、(19) 也都可将 $\Delta_\lambda$ 换成 $d_\lambda$。因此只须比较三个实际最优值。证明给出
$$
                       0\le d_\lambda\le \Delta_\lambda              \tag{30}
$$
和只以 $d_\lambda$ 计价的投影界。相对熵按次概率参考测度写作 $\int\log(d\pi/d\rho)\,d\pi$，不附加质量差。

由 (2)、(6) 与相对熵非负性，最优耦合为 (2)，且
$$
               S_\lambda(\mu,\nu)=-\mu(\log F)-\nu(\log H).
$$
此值也随给定两条网格列趋于相应切线值。为证明这一点，考虑 $1/F(x)=\int e^{\lambda B(x,y)}d\beta(y)$。把指数改为有界 Lipschitz 截断，再把 $B$ 换成 $B_n$，前面证明的两步逼近使得 $1/F$ 在 $\mu$ 的一次均值下可由此统一逼近。固定 $n$ 和截断时，积分在有限坐标紧集上随 $\beta$ 的弱收敛一致收敛；可先截去第二组坐标的尾再用一致连续性。故 $(1/F)_*\mu$ 弱收敛到相应切线量。这里 $\mu$ 在列上指每个实际第一层边际。由于 $1/F\ge c_\lambda$ 且一次矩一致有界，取对数后仍有一致可积性。另一侧相同，证明最优值的收敛。

令 $\Phi,\Psi$ 为两条边际各自自耦时 (2) 给出的对称因子。构造次概率
$$
              d\rho(x,y)= e^{\lambda B(x,y)}
                   \Phi(x)\Psi(y)d\mu(x)d\nu(y).
$$
它的两个自配分均为一，故总质量至多为一。以 $\pi_*$ 表示真正交叉最优耦合，则
$$
                       \mathsf D(\pi_*\Vert\rho)=d_\lambda .
$$
这是因为对数密度比正是 $\log(F/\Phi)+\log(H/\Psi)$。反过来，在两个自耦问题中分别用 $F,H$ 代替最优因子，并以对应自配分归一为参考概率，得
$$
    S_\lambda(\mu,\mu)\le\log Z_\lambda(\alpha,\alpha)-2\mu(\log F),
    \qquad
    S_\lambda(\nu,\nu)\le\log Z_\lambda(\beta,\beta)-2\nu(\log H).
$$
这证明 (30)。

对 $\rho$，(8) 的配方证明给出 $\int e^{U(v)}d\rho\le e^{\|v\|^2/(2\lambda)}$，因其自配分均为一。切线版本的传递同 (8)，也可对有界测试先作有限维逼近。再按 (9) 的高斯积分论证，
$$
       \log\int \exp\{\lambda\|TU\|^2/4\}\,d\rho
                         \le C\|T\|_{\rm HS}^2,\qquad \|T\|_{\rm op}\le1.
$$
熵变分立即给出
$$
             E_{\pi_*}\|TU\|^2
                 \le\frac C\lambda
                    (d_\lambda\|T\|_{\rm op}^2+\|T\|_{\rm HS}^2).    \tag{31}
$$
故 (4)–(5) 与 (13) 的所有下界可照用 (31)，上界用 (30)。

**对 (19) 的补充。** (31) 只支付二阶矩。为避免在熵变分下直接要求 (21)，把 $L$ 改为 $d_\lambda/\lambda$，并取上一节的一对截断 $\zeta,\zeta_1$，使 $\zeta X,\zeta Y$ 的律不同。令
$$
    W_J=\sum_{w\in\{\zeta,\zeta_1\}}\left[
       \sum_{l\le J}\|P_l(wU)\|_2^2
           +\sum_{l>J}2^{-4(l-J)}\|P_l(wU)\|_2^2\right].
$$
由 (31)，$E W_J\le C\mathscr L$。只在事件 $W_J\le C_1\mathscr L$ 上计算，$C_1$ 足够大，使其概率任意接近一。在此事件上，前 $J$ 带及 $j\le J$ 的各次内区磨光的平方范数均逐份记录至多 $C\mathscr L$，后者用 $\zeta_1$ 和频率乘子的快速衰减。故 (23)–(24) 及乘积估计中用到的 (21) 均由这个截断支付。需用 $\zeta_1=1$ 的区域包括系数标定所用的小内区。

投影余项及乘子的失败概率仍用原边际估计。对充分大的固定 $m_0$，(20) 的下界来自有限组坐标的两份不同边际律，因其四阶矩一致，去掉足够小概率仍保留一半。标定时的 $\|Y_w\|_{2,\Omega}\gtrsim w^{-a}$ 同样用该宽度的四阶矩至多为二阶矩平方的固定倍数，去掉小概率后仍保留原均方根的固定比例。最后 (20) 上界在条件平均下只损失固定倍数。因此 (22)–(25) 仍适用，给出声称的固定对加强。

## 一次白噪声报告的亲和度

最大值判据还可以只用未经缩放的两份普通报告。令 $p_\mu=d\mathcal L(W_0+\sqrt\lambda X)/d\gamma$，$X$ 的律为 $\mu$，$W_0$ 为独立白噪声。再以 $r_\mu$ 表示 (27) 中用 $\mu,\mu$ 的自耦得到的报告密度。分别定义
$$
    H_\lambda(\mu,\nu)=-\log\int\sqrt{p_\mu p_\nu}\,d\gamma,\qquad
    H_\lambda^*(\mu,\nu)=-\log\int\sqrt{r_\mu r_\nu}\,d\gamma .
$$
则对每一对边际，
$$
 \begin{aligned}
   0\le H_\lambda(\mu,\nu)
        &\le \tfrac12\log[Z_\lambda(\mu,\mu)Z_\lambda(\nu,\nu)],\\
   0\le H_\lambda^*(\mu,\nu)&\le d_\lambda(\mu,\nu).                 \tag{32}
 \end{aligned}
$$
若 $\mathcal K$ 不止一个元素，则两项在 $\mathcal K^2$ 上的最大值都与 $P_\lambda$ 同阶。若 $\mathcal K$ 只有一个元素，它们在 $\mathcal K^2$ 上恒为零。固定强度从原格取联合上极限也得到这两个最大值，因普通报告与 (27) 的报告密度均随磁场子列在 $L^1(\gamma)$ 中收敛。

先看第一行的上界。在有限网格上 $F=\sqrt{p_\mu}$ 与 $H_0=\sqrt{p_\nu}$ 皆为偶凸函数，因对数密度为常数加对数 Laplace 变换。给两份标准高斯 $W_1,W_2$ 同坐标相关系数 $s$，置 $u(s)=E F(W_1)H_0(W_2)$。两次高斯分部积分给
$$
         u'(0)=0,\qquad
         u''(s)=E\,\operatorname{tr}[\nabla^2F(W_1)\nabla^2H_0(W_2)]\ge0 .
$$
有限个指数的混合及其平方根满足分部积分所需的增长控制。于是 $u(1)\ge u(0)$。用 Hölder，
$\int F\,d\gamma\ge(\int p_\mu^2\,d\gamma)^{-1/2}=Z_\lambda(\mu,\mu)^{-1/2}$，另一边相同。取极限即得。第二行中，亲和度正是 (29) 后次概率 $\rho$ 的总质量，因为两份自耦报告密度分别为相应单层密度的平方。相对熵下盖于负对数总质量，给出 (32)。

**用许多稀疏窗分辨。** 仍按 (10) 和 (12) 选择 $h,\mu,\nu$，令 $A=A(h)$。固定有限个实光滑紧支窗 $f_i$，可保证其中至少一个 $f$ 满足
$$
  \left|E_\mu\cos\left(A^{-1} X(f_{h,z})\right)
           -E_\nu\cos\left(A^{-1} Y(f_{h,z})\right)\right|\ge c_*,
   \qquad f_{h,z}(x)=h^{-3} f((x-z)/h).                             \tag{33}
$$
确实，翻号对称使余弦特征函数决定律，对 (12) 相同的紧集取有限开覆盖即可。常数与窗组先于 $L$ 的最后选择固定。

在 $D$ 内布置 $n\asymp h^{-3}$ 个中心，使所有窗及其充分大的固定倍缓冲不交。考虑
$$
               T(V)=\frac1n\sum_z\cos\big(A^{-1}V(f_{h,z})\big).
$$
在每份原场下，此量与其各自均值的偏差超过 $c_*/8$ 的概率至多为 $C e^{-cn}$。在原格给定所有缓冲外的自旋，各窗条件独立。由[图样密度比](../fk/mixing.md)，缓冲倍数取到充分大时，每项的条件均值与无条件均值之差至多为 $c_*/32$。条件 Hoeffding 后取固定指标的网格极限即可。

现在用报告 $W$ 读取 $V=W/\sqrt\lambda$ 或 $W/(2\sqrt\lambda)$，前者用于普通报告，后者用于自耦报告。把前者与其原信号 $X$ 比较，后者与自耦两份原信号中的第一份 $X$ 比较。两种情况下所有实 $v$ 均满足
$$
         E e^{(V-X)(v)}\le \exp(C\|v\|_2^2/\lambda).
$$
第一种直接用高斯，第二种还用 (8) 中自耦的 $\Delta_\lambda=0$。对整组 $A^{-1}f_{h,z}$，因支撑不交且 (10) 成立，误差向量在任一单位方向上的次高斯参数至多为 $C/\sqrt L$。故 $L$ 足够大时，
$$
  \Pr(|T(V)-T(X)|>c_*/8)
       \le\Pr\left(\frac1n\sum_z |(V-X)(f_{h,z})/A|^2>(c_*/8)^2\right)
       \le C e^{-cn}.
$$
末步仍为 (9) 证明中的高斯积分。因而对 (33) 两个均值之间的中点作阈值检验，两侧错误率均至多 $C e^{-cn}$。在检验事件及其补集上分别用 Cauchy，亲和度至多为 $C'e^{-c'n}$。这就给出两种最大值的匹配下界。尤其 (5) 的 $M_\lambda$ 可换成普通报告的最大负对数亲和度，无需计算任何跨格宽缩放因子。
