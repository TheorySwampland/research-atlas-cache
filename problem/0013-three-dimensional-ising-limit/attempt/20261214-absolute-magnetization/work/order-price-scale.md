# 等压端点表在原格的伸缩和反演

用[等压稿](order-price.md)的 $J_c(q)$，其中 $q$ 是概率表，$c>0$ 固定。对非零非负光滑紧支窗 $f$ 取
$$
 w_{R,i}(f)=R^{-3} f(i/R),\qquad
 q_{R,i}(f)=w_{R,i}(f)/\sum_j w_{R,j}(f),\qquad
 B_R(f)=\exp[-J_c(q_R(f))].
$$
以下固定[题定模型](../../../problem.md)。用[频率估计](../../20261211-critical-magnetic-path/paper/scale.tex)的 MMS、临界点态二点下界 $G(z)\gtrsim(1+|z|)^{-2}$ 及滑动易感率上界 $\chi_{br}/\chi_r\le C b^2$，还用[原格插层序](../../20261211-c4-01-dilation-order/gauge/layer.md#结论)。不假定端点单剂量增键猜想。

**结论**　对全部充分大的实半径，
$$
    0<c_f\le-\partial_{\log R}\log B_R(f)\le C_f<\infty.            \tag{1}
$$
任取同类参考窗 $g$，
$$
 \boxed{\qquad
    \mathrm C\quad\Longleftrightarrow\quad
       \text{每个 } f \text{ 都有 }\lim_{R\to\infty} B_R(f)/B_R(g).
    \qquad}                                                       \tag{2}
$$
窗的常数倍给相同的概率表。只须一个固定 $c$，且 (1) 中分配到各站的磁场会自适应地重新调整。

## 原格任意步长的等压变化

设 $q$ 支在 $[-MR,MR]^3$ 且 $\max_i q_i\le M/R^3$。假定在边长 $R/M$ 的某个格立方内 $q_i\ge1/(MR^3)$。令 $u$ 在 $[0,1)^3$ 均匀，对 $1\le t\le2$ 取共同格点映射 $z\mapsto \lfloor t(z+u)\rfloor$。记按 $u$ 平均后的概率表推前算子为 $T_t$。则
$$
          J_c(T_t q)-J_c(q)\ge c_{M,c}(t-1)                       \tag{3}
$$
对充分大 $R$ 成立。特别若 $q$ 来自一张逐胞常量概率密度，$T_t q$ 正是伸缩后重新按格胞积分的表，不要求步长超过一格。

令 $h$ 为[等压最优磁场](order-price.md#等压读数)，$P(h)=c$。按 $V(a)=\sum a_i\sigma_i$ 写。凸序给
$$
 e^c-e^{P(T_t h)}
    \ge \tfrac12\left[EV(h)^2-EV(T_t h)^2\right].
$$
确实，$\cosh x-x^2/2$ 是凸函数。此处按每个 $u$ 先作插层，再用 Jensen 取平均。方差差至少是共同映射造成的平均损失。每一站对的损失非负，因为各坐标间距只增不减。在正平台内 $h_i\gtrsim1/(R^3s_R)$，其中 $s_R=\sqrt{\chi_R/R^3}$，见[等压稿 (6)–(7)](order-price.md#原格上的端点与磁化)。故只计平台内站对已够。

取 $L=\lfloor R/(3M)\rfloor$。对每个 $|z|_\infty\le L$，平台内有 $\gtrsim_M R^3$ 组站对给出该位移。只把第一轴距离 $n=|z_1|$ 拉开，另两轴冻结。对固定横向位移 $z'$，记 $g_n=G(n,z')$，$\widetilde g$ 为分段线性插值。共同映射的一维距离为 $\lfloor tn\rfloor$ 或 $\lceil tn\rceil$，均值恰为 $tn$。因此平均方差损失至少为
$$
  \frac{c_{M,c}}{\chi_R}
      \sum_{|z'|_\infty\le L}\sum_{n=1}^L (g_n-\widetilde g(tn)).
$$
对 $1\le j\le L$，差 $g_j-g_{j+1}$ 的系数为 $\sum_{n=1}^j\min(1,(tn-j)_+)$，至少是 $c(t-1)j$。若 $(t-1)j\le2$，只看 $n=j$；否则取 $j-n\le(t-1)j/(2t)$。并有
$$
 A_L:=\sum_{|z'|_\infty\le L}\sum_{j=1}^L j(g_j-g_{j+1})\gtrsim\chi_L.   \tag{4}
$$
确实，取大固定 $b$，$l=\lfloor L/b\rfloor$，$\eta=(2l+1)/(2L+1)$。由滑动上界，
$\chi_l-\eta^3\chi_L\gtrsim_b\chi_L$。逐坐标将内区间和换为 $\eta$ 倍外区间和，作三次望远镜。单根纤维的差不超过 $\sum_{j=0}^{L-1}(2j+1)(g_j-g_{j+1})$，由外和至少为 $(2L+1)g_L$ 即得。其它两轴的系数非负且至多一。三轴对称故总差至多为 $9A_L$ 加上三个过原点的面和。后者由[面和估计](order-dilation.md#两个辅助核)至多为 $C\chi_L^{2/3}=o(\chi_L)$。这证明 (4)。

于是 $P(T_t h)\le c-c'_{M,c}(t-1)$。GHS 给 $P(\gamma a)\le\gamma^2 P(a)$ 对 $\gamma\ge1$ 成立。故 $\gamma T_t h$ 在 $\gamma=1+c''_{M,c}(t-1)$ 时仍可行。对数 Jensen 给
$$
 \sum_j(T_t q)_j\log\frac{(T_t h)_j}{c(T_t q)_j}
         \ge\sum_i q_i\log\frac{h_i}{c q_i}.
$$
代入等压最优化式即得 (3)。这一步同时付了格层拉开的二点损失和重新调整端点表所需的代价。

## 点权的导数

对 $q=q_R(f)$ 的最优磁化 $m_i$，在任意给定的 $O_f(R)$ 盒内有
$$
             C_f\ \ge\ m_i/s_R\ \ge\
               c_f\max(R^{-1}, f(i/R)^2) .                       \tag{5}
$$
上盖由等压稿。下盖的第一项用 $G(z)\gtrsim(1+|z|)^{-2}$、$\sum h_i\gtrsim s_R^{-1}$ 及 $\chi_R\lesssim R^2$。第二项记 $a=f(i/R)>0$。因 $|\nabla f|^2\le C_f f$，在半径 $c R\sqrt a$ 内 $f(j/R)\ge a/2$。上盖与配额给此处 $h_j\gtrsim a/(R^3s_R)$。按 $m_i\ge e^{-c}(Gh)_i$ 在该球内求和并用滑动上界，得第二项。半径小于一格时只需首项。

对数半径微分记为点。$\sum_i\dot q_i=0$，$|\dot q_i|\lesssim_f R^{-3}\sqrt{f(i/R)}$，故
$$
 \left|\partial_{\log R}J_c(q_R(f))\right|
       =\left|\sum_i\dot q_i\log(m_i/s_R)\right|\le C_{f,c}
$$
由 (5) 得到，在零点处用[切平面公式](order-price.md#等压读数)。为证严格下界，取 $d=R^{-1/2}$，$S=(1+d)R$。格胞内常量密度的平均实现给
$\|q_S(f)-T_{1+d}q_R(f)\|_1=O_f(R^{-1})$，由两宽的光滑采样误差即可。以 $q_S$ 为切点，用 (5) 的第一项及 (3) 得
$$
 J_c(q_S)-J_c(q_R)\ge c_{f,c} d-O_{f,c}(R^{-1}\log R).
$$
再以 $q_R$ 为切点，
$$
 J_c(q_S)-J_c(q_R)
    \le -\sum_i(q_{S,i}-q_{R,i})\log(m_i/s_R)
    =d\,\partial_{\log R}J_c(q_R)+O_{f,c}(d^2\log R).
$$
最后一步因为二阶对数导数窗有紧支且一致有界，故概率表的二阶导数在 $\ell^1$ 有一致上界。两式合并得 (1)。这里没有把有限倍率估计直接求导。


## 从固定场到分配表

为证明 (2)，先记对非零非负有限表 $w$ 的普通等压单位为 $L_c(w)$，由
$$
      P(w/L_c(w))=c
$$
决定。零场指数的二次项下界和 Wick 上界给 $L_c(w)\asymp_c\sqrt{E V(w)^2}$。写 $L_R(f)=L_c(w_R(f))$。固定 $c$ 时
$$
   \mathrm C\quad\Longleftrightarrow\quad
       \text{每个 }f\text{ 都有 }\lim_{R\to\infty}L_R(f)/L_R(g).    \tag{6}
$$
正向用紧性、二点非退化和 Wick 即得。为说明反向，按 $L_R(g)$ 归一，取两枚切线 $X,Y$。每个非零非负窗 $f$ 上有唯一共同的 $t>0$ 使 $\log E e^{tX(f)}=\log E e^{tY(f)}=c$。任取固定 $k$，把窗换成 $k$ 个相同窗的远平移之和。固定平移量后先取切线，再让平移间距趋无穷。[绝对值稿](absolute.md)所用的稀疏复制论证同样适用。具体地，间距 $D$ 时异份协方差被 $C_f/D$ 控制，由 $G(z)\lesssim\chi_{|z|}/|z|^3$ 和滑动上界得到。FKG 给各份渐近独立，固定 $k$ 的 Wick 界使正指数矩也收敛。实数平移时可先四舍五入到格点，光滑误差在二次均值下趋零。故有共同 $t_k>0$ 使
$$
       \log E e^{t_k X(f)}=\log E e^{t_k Y(f)}=c/k .
$$
$t_k$ 严格降至零，解析唯一性给两边全部矩母函数相同。在非负窗族的正线性组合上使用同一结论，得联合律相同。任意实窗是两个非负窗之差，遂得全场同律。再按原探针方差归一给 $\mathrm C$。

有限表的反演恰为
$$
 \log L_c(w)=
     \max_{q\in\Delta(\operatorname{supp} w)}
       \left[\sum_i q_i\log\frac{w_i}{c q_i}-J_c(q)\right].          \tag{7}
$$
事实上 $h=w/L_c(w)$ 在 $J_c$ 中可行，等号由
$$
       q_i^*=\frac{h_i m_i(h)}{\sum_j h_jm_j(h)}
$$
达到。对任意候选 $q$，右边括号距最大值至多为
$$
                 \sum_i q_i\log(q_i/q_i^*) .                      \tag{8}
$$
这是在 $q^*$ 使用[切平面上界](order-price.md#等压读数)。因此反演中无需知道随格距变化的精确最优表。

假定 (2) 右边成立。对任一 $f$，我们证 $L_R(f)/B_R(g)$ 收敛，即得 (6) 右边。由基本二点比较及[等压稿 (6)](order-price.md#原格上的端点与磁化)该商在正常数之间。对固定光滑概率密度 $\rho$，支撑紧含于 $\{f>0\}$，用 $q_R(\rho)$ 代入 (7) 并减去 $\log B_R(g)$。其值收敛，因为第一项趋于 $\int\rho\log(f/(c\rho))$，剩余项为 $\log(B_R(\rho)/B_R(g))$。

沿上极限子列，取 $w=w_R(f)$ 和 (7) 的 $q^*$。则格点函数 $R^3 q_i^*$ 一致有界，在物理坐标 $i/R$ 中一致 Lipschitz，且 $\le C_f f(i/R)$。确实 $h_i\lesssim R^{-3}s_R^{-1}$，$m_i\le(Gh)_i\lesssim s_R$，分母在 $[c,2c]$。对 $|y|\le R$，平移磁场再沿线段积分，由 FKG 和 GHS 得
$$
 |m_{i+y}-m_i|\le\sum_j G(i-j)|h_{j+y}-h_j|
      \lesssim_f s_R |y|/R
$$
在固定倍盒内成立。结合 $f$ 的 Lipschitz 界即得所述性质。逐胞多线性插值，再取子列，$R^3q_i^*$ 在紧支盒上一致趋于连续概率密度 $\rho_*(i/R)$。任给 $\epsilon>0$，取一光滑概率密度 $\rho$，支撑紧含于 $\{\rho_*>0\}$，且 $\rho\le(1+\epsilon)\rho_*$。可先截取 $(\rho_*-\delta)_+$，作小半径光滑化并重新归一。于是沿此子列，在 $\rho$ 的支撑上 $q_R(\rho)\le(1+2\epsilon)q^*$。由 (8) 与上段的全列收敛，所求对数商的上下极限差至多为 $\log(1+2\epsilon)$。令 $\epsilon$ 下降至零完成此向。

## 从唯一性到最优场的连续极限

设 $\mathrm C$ 成立，$Z_R\asymp s_R$ 是原探针标准差，$X$ 是按此归一的唯一极限。写 $\rho=f/\int f$，$P_X(v)=\log E e^{X(v)}$。有更具体的公式
$$
 \lim_{R\to\infty}[J_c(q_R(f))+\log Z_R]
   =\sup_{\substack{v\ge0,\ P_X(v)\le c\\ \min_{\operatorname{supp} f} v>0}}
                  \int \rho\log\frac{v}{c\rho} ,                   \tag{9}
$$
其中只取光滑紧支窗。下界对任一候选 $v$ 取 $h=w_R(v)/Z_R$，若有必要乘以趋于一的下调因子。由压力收敛及和式收敛即可。

上界不能直接假定最优场在窗边界连续。取上极限子列，$h^*$ 为各格最优场，按[等压稿 (6)](order-price.md#原格上的端点与磁化)有 $Z_R\sum h_i^*\lesssim1$。取非负光滑紧支窗 $u$ 在 $\operatorname{supp} f$ 的两单位邻域有正下界，且足够小以使 $h^0=w_R(u)/Z_R$ 可行。置
$$
      h'=(1-\epsilon)h^*+\epsilon h^0,\qquad
      \widetilde h=\pi_R*h',\qquad
      \pi_R(y)=\frac{\varphi_\delta(y/R)}{\sum_z\varphi_\delta(z/R)},
$$
其中 $\varphi_\delta$ 是支在半径 $\delta<1$ 球内的光滑概率密度。由凸性及格平移不变性，二者均可行。第一次变换的目标损失至多 $-\log(1-\epsilon)$。第二次用对数 Jensen，损失至多为
$$
   \sum_i(q_R(f)-\check\pi_R*q_R(f))_i\log(R^3 Z_R h'_i)
          \ \le\ C\delta(1+|\log\epsilon|).
$$
此处只在系数的支撑上求和。系数逐点为 $O(\delta R^{-3})$，该盒内 $R^3 Z_R h'_i\gtrsim\epsilon$ 在所需邻域成立，正对数用 $\log^+ a\le a$ 及总质量控制。

固定 $\epsilon,\delta$ 后再取子列，$Z_R\sum_i h'_i\delta_{i/R}$ 弱收敛至紧支有限测度 $\mu$，于是 $R^3 Z_R\widetilde h_i$ 一致逼近 $v(i/R)$，$v=\varphi_\delta*\mu$ 在 $\operatorname{supp} f$ 有正下界。由固定盒二点上界和 Wick，紧支盒内的一致误差在归一后引起的场误差二次均值趋零，指数矩也收敛。故 $P_X(v)\le c$。平滑后的目标趋于 (9) 中该 $v$ 的值。先令 $\delta$ 再令 $\epsilon$ 下降至零，得 (9)，相减即为 (2) 中尚余方向。

两式 (1) 和 (2) 留下的困难是不同窗的累计伸缩速率之差能否收敛。单表严格增长与每个正键的单调性都不足以直接消去这个差。
