# 磁三次响应在横向频率上的非零值

ising-04，Lacia。三维最近邻单位耦合、精确临界、零场、无限体积自由态。以下按同题候选上游推导。采用 [磁谱与滑动幂](../pressure.md#输入)、[远磁荷 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、[三次非零 (4)](../fisher/carrier.md)、[锐时间 Markov 性](../../20261211-tangent-uniqueness/fk/sharp.md) 与 [谱锥 (1)](../../20261211-tangent-uniqueness/fk/single.md)。不用尺度协变。下面的横向指固定时间轴的正交补。

记 $Z$ 是上述模型的一条实际磁切线，取 $K_Z(e_1)=1$ 的轴距规范或固定非负探针方差一的规范。记
$$
        g_Z(r)^2=K_Z(re_1),\qquad Z^{[r]}(x)=Z(rx)/g_Z(r).
$$
令 $1/2<a\le b<3/4$ 使 $c(s/r)^b\le g_Z(r)/g_Z(s)\le C(s/r)^a$ 于所有 $0<s\le r$ 一致。$Z_t(f)$ 记法向时间 $t$ 上二维 Schwartz 窗 $f$ 的面磁迹。$\mathcal L_Z$ 是远磁荷，单位为 $\mathcal L_Z(Z(F))=\int F$。

称二维窗组 $\mathbf f=(f_i)_{i=1}^n$ 分离，若 $\widehat f_i\in C_c^\infty(\mathbb R^2)$，且给定这些支撑后，任意非空真子组支撑的 Minkowski 和均不含零。允许复窗，磁矩与磁荷均多线性延拓。缩小支撑或施以光滑乘子保留分离性。定义
$$
 \begin{aligned}
     A_Z(u,v;\mathbf f)&=\mathcal L_Z\big(Z_0(f_1) Z_u(f_2) Z_v(f_3)\big),\\
     B_Z(\mathbf f)&=\int_{\mathbb R^2} A_Z(u,v;\mathbf f)\,du\,dv
                   \qquad(\mathbf f\ \text{是分离的三枚二维窗}).
 \end{aligned}
$$
则对一组固定的分离频率支撑，某个 $c>0$ 和固定 Schwartz 半范数 $p$ 使
$$
   |A_Z(u,v;\mathbf f)|
        \le C e^{-c(|u|+|v|)}\prod_{i=1}^3 p(f_i).                 \tag{1}
$$
$B_Z$ 对切线连续。可取有限组分离三窗 $\mathbf f_j$ 与 $c_0>0$ 使
$$
               \boxed{\qquad
                  \max_j |B_Z(\mathbf f_j)|\ge c_0 .
                      \qquad}                                       \tag{2}
$$
在后续使用时，只要对每个给定 $Z$ 有一组 $B_Z\ne0$。

## 远端逼近

取非负光滑紧支概率窗 $\rho,\phi$，$\rho$ 支在原点单位球，$\phi$ 支在法向时间区间 $[1,2]$ 内。写 $\phi_L(x)=L^{-3}\phi(x/L)$。给定半径 $H\ge1$ 的中心球内局部奇读数 $F$，有
$$
 \begin{aligned}
    |\mathcal L_Z(F)|&\le C E|F|/g_Z(H),\\
    \left|\frac{E[F Z(\phi_L)]}{E[Z(\rho)Z(\phi_L)]}
                              -\mathcal L_Z(F)\right|
              &\le \frac {C E|F|}{g_Z(H)}(H/L)^\eta
                        \qquad(L\ge C_*H).                          \tag{3}
 \end{aligned}
$$
这是 [远端逼近 (2)](../../20261211-tangent-uniqueness/transport/charge.md) 按远端积分，分母以同式用于近端 $\rho$，有 $E[Z(\rho)Z(\phi_L)]\asymp g_Z(L)^2$。具体地在原格，先用固定 $H,L$ 的光滑体读数，逐站用 (2) 乘远端权，$g$ 的格上比值换为切线比值只需双侧可比。除以相同构造的分母，再沿给定格距列取极限。[远磁荷 (3)](../../20261211-tangent-uniqueness/transport/charge.md) 给左端的局部极限与规范，$\eta>0$ 可统一减小。局部面读数的有限乘积用法向磨光在各固定阶范数中逼近，支撑只略增大。局部荷界给同样的延拓。更一般地对只需第一行的局部可积变量，用该行连续延拓。

每个平面窗任意固定阶范数由其固定 Schwartz 半范数控制，因滑动幂给 $K_Z(x)\le C(1+|x|^{-2b})$，$2b<2$，再用 Wick。面读数的联合矩随切线连续。确实频谱比较给
$$
    k_Z(p)\le C\big(|p|^{-3+2a}\mathbf1_{|p|\le1}
                         +|p|^{-3+2b}\mathbf1_{|p|>1}\big).
$$
乘 $|\widehat f(q)|^2$ 后在 $p=(q,s)$ 上可积，故法向磨光到锐面有一致二次逼近，再用高矩插值。轴距规范的紧性使用 [三窗稿](../fisher/carrier.md#统一非零的三次系数) 的同一输入。由 (3) 得到固定紧支面窗磁荷对切线连续。按半径二幂分片，局部代价至多多项式，故同样适用于 Schwartz 窗。这也定义了 $A_Z$。$\mathcal L_Z$ 在旋转或平移局部读数时不变，由远端任取方向、近端概率窗任取的极限公式得出。

## 时差指数上盖

用 $R=1+\max(|u|,|v|)$。令 $F=Z_0(f_1) Z_u(f_2) Z_v(f_3)$。对 $L\ge C_*'R$，(3) 给
$$
          \left| A_Z(u,v;\mathbf f)-
             \frac{E[F Z(\phi_L)]}{E[Z(\rho)Z(\phi_L)]}\right|
                    \le C R^C L^{-\eta}\prod_i p(f_i).              \tag{4}
$$
为此以横向半径 $D\ge1$ 分片，取三片号的最大半径，$H=3(R+D)$。若 $C_*H\le L$，用 (3) 后求和。其余片有 $D\gtrsim L$，荷项只耗 $H^b$，分式由 Cauchy 及 $\|Z(\phi_L)\|_2\lesssim g_Z(L)$ 只耗 $L^b$。调大 $p$ 的权指数即可。下面对分式中的 $F$ 用原来的频率支撑，不对空间片用分离性。

取 $0,u,v$ 排序后最大的相邻空隙 $\ell$，早于该隙的一组为三窗真子组，横向平移谱距零至少 $\xi>0$。远端窗完全在该隙之后。[动量稿 (3)](../intertwine/momentum.md#固定一条时间方向) 的谱锥论证用在左组，右组由 Hölder 控制，得
$$
           |E[F Z(\phi_L)]|
                  \le C e^{-\xi\ell}g_Z(L)\prod_i p(f_i).
$$
右端可用整个 $Z(\phi_L)$ 的固定阶范数，因其读数在分隔面以后的资料内。这一步不要求它在横向有窄频谱。由 $2\ell\ge R-1$，取 $L=C_*'R e^{c'R}$，$c'>0$ 足够小使 $bc'<\xi/2$。结合 (4) 即得 (1) 与 $B_Z$ 的连续性。

## 三枚总和为零的动量共面

按 [动量稿 (1)](../intertwine/momentum.md) 的常数约定定义三次磁荷的约化分布 $T_Z$，
$$
        \mathcal L_Z\left(\prod_{i=1}^3 Z(F_i)\right)
               =\left\langle T_Z,\prod_i\widehat F_i(p_i)\right\rangle,
                  \qquad p_3=-p_1-p_2 .
$$
这里用三维 Schwartz 窗。二幂分片和 (3) 给连续性，平移不变使总动量上仅有点质量。该分布在 $\mathcal O_3=\{p_1,p_2,p_3\ne0\}$ 上有实解析密度。逐项说明 [动量稿 (3)–(5)](../intertwine/momentum.md) 的适用性。在任一正则构形，取法向不平行于这三枚动量。横向投影在小邻域满足分离，(1) 对固定支撑的横向乘积测试给法向时间差 Fourier 变换的固定全纯管及 Schwartz 半范数界。对一般光滑紧支横向测试，第三窗在前两窗支持的负和上取一，其余两槽用带截断 Fourier 级数分解，所需半范数只随级数指标多项式增长，故取固定有限阶导数上盖即可。法向积分与三维读数相容，由面读数磨光及 (3) 的多项式局部代价可逐片验证。由此得到动量稿 (4) 的逐坐标分布导数界。可选三根正交轴均不平行于任一 $p_i$，其横向分离同时成立。按该稿 (5) 在内盒作截断后 Fourier 反演即得解析性。实值性由中心反演及实场给出。

约定约化密度对普通 Lebesgue 体积，$\widehat F(p)=\int e^{-ipx}F(x)\,dx$。在分离三窗上因此有
$$
           B_Z(\mathbf f)
             =(2\pi)^2\int T_Z\big((q_i,0)_{i=1}^3\big)
                      \prod_i\widehat f_i(q_i)\,dq_1dq_2,
                               \qquad q_3=-q_1-q_2 .                \tag{5}
$$
常数来自两个法向差变量的 Fourier 反演。这里有连续密度且 (1) 绝对可积，无须对任意分布取截面。

[三次非零 (4)](../fisher/carrier.md) 给一枚三维 Fourier 紧支且避开零的窗，使三次荷非零。其三槽总和零的支撑已包含于 $\mathcal O_3$，所以存在非零密度点。三枚动量之和为零，张成至多二维，用同一个旋转送入 $s=0$。旋转不变性和 (5) 给一组三枚分离横向窗使 $B_Z\ne0$，可取 Fourier 端非负小窗。最后由连续性与紧性取有限覆盖，得到 (2)。对另一规范只需用 $\mathcal L_{cZ}(F(cZ))=c^{-1}\mathcal L_Z(F(cZ))$。
