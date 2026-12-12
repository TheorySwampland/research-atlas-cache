# 升温场四点函数的指数加权双侧界

在[升温场](field.md)与[二点谱](plane.md)的前提下，写 $C(x)=C_t(|x|)$，$U=-\kappa_4(X_t)$，$U\ge0$。以下 $p_i$ 是三维**实 Laplace 权**，$\sum_i p_i=0$，$|p_i|<m$。记
$$
    G(p)=\int e^{p\cdot x} C(x)\,dx,\qquad
    B(k)=\int e^{k\cdot x} C(x)^2\,dx,\qquad
    T(\mathbf p)=\int e^{\sum_i p_i\cdot x_i}
                     U(x_1,x_2,x_3,0)\,d^3x_1d^3x_2d^3x_3 .
$$
最后一式用平移不变的相对坐标密度，也可令 $x_4$ 在单位立方中积分。$B(k)$ 在 $|k|<2m$ 有限，因为 $4\beta<3$ 且有[二点式 (1)–(2)](plane.md)。有与权无关的 $C_*>0$ 使
$$
 \boxed{\qquad
   \frac1{3\sum_{j=2}^4 B(p_1+p_j)}
       \ \le\ \frac{T(\mathbf p)}{\prod_{i=1}^4 G(p_i)}
       \ \le\ C_* .
       \qquad}
 \tag{1}
$$
在两两和的模均严格小于 $2m$ 的四条外壳上，这个双侧界不会因各 $G(p_i)$ 发散而退化。这里逐格取场极限后才将指数权逼到边界。

## 两个双流根

有限自由盒取四枚固定端点，写格上二点为 $g$，$g_i(z)=g(x_i,z)$。对 $j\in\{2,3,4\}$，其余两枚为 $k,l$。记 $V_j=g(x_1,x_j)g(x_k,x_l)$。在两对各取独立的有源流加空源流，$K_1,K_2$ 分别为其完整源根。$U_{\rm lat}$ 指未定标的负四阶累积量。采用[固定四端稿](../20261211-tangent-uniqueness/paper/pointwise.tex)的 pointvisit 及[有限图首碰证明](../20261211-critical-magnetic-path/paper/fourth.tex)（176765b9、b70dac2f）。所用部分是有限图恒等式与不等式，耦合强度可为此处的 $\beta_R(t)$。对任意非负访问权 $u$ 令 $N_j=\sum_{z\in K_1\cap K_2}u(z)$。则
$$
 \begin{aligned}
    U_{\rm lat}&\le 2V_j\Pr(K_1\cap K_2\ne\varnothing),\\
    2\sum_z u(z)\prod_i g_i(z)
       &\le \sqrt{U_{\rm lat}}\sum_{j=2}^4\sqrt{V_j E N_j^2},\\
    V_j E N_j^2
       &\le\sum_{z,z'}u(z)u(z')g(z,z')^2
          [g_1(z)g_j(z')+g_1(z')g_j(z)]\\
       &\hspace{41mm}\cdot [g_k(z)g_l(z')+g_k(z')g_l(z)] .
 \end{aligned}
 \tag{2}
$$
第一式要注意只看两条有源流的连通并不逐份蕴含两个独立完整根相碰。用原稿 avoidpair，给出第一枚单流源根后，两条有源流不接通和该单根避开第二个完整根的概率分别为 $r E w$、$r E w^2$，$0\le r,w\le1$。故后者不大于前者，且由 Cauchy 至少为前者平方。由换源 $U_{\rm lat}=2V_j$ 乘两有源流接通概率，得第一式及单根命中概率乘 $V_j$ 至多 $U_{\rm lat}$。第二式在每个指定访问点沿用原稿的三种配对中至少两种首碰可切换，再将访问点加权相加、作 Cauchy。末式为[双访上界](../20261211-critical-magnetic-path/paper/annulus.tex)。双根交集上盖亦见 [Aizenman–Duminil-Copin，式 (3.14)](https://arxiv.org/pdf/1912.07973#page=12)。

## 粗盒上盖

令 $Q_v=v+[0,1)^3$，$v\in\mathbb Z^3$，$c_v=\int_{Q_v} C(z)\,dz$。则
$$
   \int_{\prod_i Q_{v_i}} U(\mathbf x)\,d\mathbf x
                           \le C \sum_{w\in\mathbb Z^3}\prod_{i=1}^4 c_{v_i-w}.
 \tag{3}
$$
先在格上，对 (2) 第一式以两根同时碰到 $R Q_w$ 作并界。对一枚根及格盒 $D$，用[热臂盒边稿 (4)](../20261211-tangent-uniqueness/scale/boundary.md)的有限图不等式
$$
          g(x,y)\Pr^{xy,0}(K\cap D\ne\varnothing)
                          \le m_D(x)m_D(y),
$$
其中 $m_D$ 是 $D$ 全钉正的响应。还可随时用平凡上界 $g(x,y)$。若两枚端点都距 $R Q_w$ 至少固定大倍 $R$，以固定个足够小的盒覆盖 $R Q_w$，对每个小盒用[内盒去接线 (1)](interior.md)，得上界 $C G(x,z_w)G(y,z_w)/q_R$，其中 $z_w$ 为 $Rw$ 的最近格点，$G$ 是所用温度的齐次无限格二点。移动到 $z_w$ 用有界次小盒 Harnack。可以先将钉点磁化由 GKS 增域至全格，故靠近耗尽边界没有例外。

若一端离 $w$ 有界个物理单位，另一端充分远，用平凡上界 $G(x,y)$ 后移动近端至 $z_w$，费用至多 $C G(z_w,y)$。若两端皆在固定有界范围，则只在两端点各自单位盒内取格胞平均，$G(x,y)$ 的平均至多 $C q_R$。这包括完全重合的格点。三个情形合起来，每根的端点双平均除以 $q_R$ 后，都由常数乘两枚相应的单位盒平均二点除以 $q_R$ 的乘积上盖，近端的归一均值有固定正下界。由[质量 (1)](mass.md)和[内盒 (1)](interior.md)这些界可统一取固定比例。两根独立，故可先耗尽再传场列。各个固定位置盒的归一平均趋于相应的 $c_v$（用 $u_R^2$ 归一，$u_R^2 q_R$ 在固定正上下界内）。盒和的长尾由质量界统一控制，故得 (3)。

将 $x_4$ 锚在 $Q_0$，指数在每个单位盒内变化至多固定倍。对 (3) 先求前三个盒号，再令第四个相对盒号为 $-w$，因 $\sum_i p_i=0$ 共同平移因子消去，得到 (1) 的上界。该论证也给复参数在 $|\operatorname{Re}p_i|<m$ 内的绝对收敛和全纯性。

## 加权首碰下界

取非负紧支端点权 $w(\mathbf x)$，$u$ 也是非负紧支，先取连续。将 (2) 中第二式对端点乘权积分，用一次 Cauchy 和 $(\sum a_j)^2\le3\sum a_j^2$。每个点体元 $R^{-3}$，$g$ 换成 $u_R^2g$，$U_{\rm lat}$ 换成 $u_R^4 U_{\rm lat}$，等式左右的齐次次数相符。先耗尽再传场列，得
$$
 \begin{aligned}
  4\left[\int w(\mathbf x)\int u(z)\prod_i C(x_i-z)\,dz\,d\mathbf x\right]^2
  &\le 3\left[\int w U\right]\sum_{j=2}^4 I_j(w,u),
 \end{aligned}
 \tag{4}
$$
$I_j$ 是 (2) 最后两行换为连续核后的 $w$ 加权积分。为核实 $g^2$ 的传递，齐次二点在正象限各坐标非增，来自[镜像比较](surface.md#反射比较)。格胞密度的分布极限 $C$ 连续于原点以外，故用两侧小矩形的平均夹逼得几乎处处收敛。格胞核上界在近处是 $C' |x|^{-2\beta}$，其平方可积。其它每个端点只出现一次，对它们各自积分后剩余 $|z-z'|^{-4\beta}$ 可积。故对上述乘积可用支配收敛。$U$ 的积分由场矩及 Wick 绝对上盖传递。

最后令 $w$ 单调增至 $\zeta(x_4)\exp(\sum p_i\cdot x_i)$，其中 $\zeta$ 非负紧支、积分一，令 $u\uparrow1$。记 $P=\prod_i G(p_i)$。左侧方括号为 $P$，右侧第一因子中积分为 $T(\mathbf p)$。在各 $I_j$ 展开后，每个端点恰连到 $z,z'$ 之一，各两个端点。平移变量的 $\zeta$ 积分为一，四个腿的相对坐标各给 $G(p_i)$，余下 $z-z'$ 的积分为 $B(p_i+p_l)$，此处 $i,l$ 是连到同一端的两腿。十二项中三种无序二二分割各出现四次，故 $\sum I_j=4 P\sum_{j=2}^4 B(p_1+p_j)$。代回 (4) 并约去 $P>0$ 即得 (1)。
