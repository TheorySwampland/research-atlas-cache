# 近均匀压力的周期共轭极限

**条件证明。** 用[有号平壁二阶展开](../audit/variation.md)、[体积余项 (1)–(2)](deficit.md)、[支撑压振幅 (8)](pressure.md)和[周期共轭](../stationary/dual.md)。先取格极限，再令压力扰动趋零。不要求原格已经有尺度律。

设粗周期 $P\to\infty$，格胞放大倍数 $a=a(P)\ge1$ 任意，$R=aP$。在细格取原壁三点核 $J$，假设
$$
                  R^3 J(\lfloor R x\rfloor)\longrightarrow j(x)
                                     \qquad(x\ne0)                 \tag{1}
$$
在离零紧集上一致。沿实际磁切线，$j=j_X$ 见[二阶稿 (1)](../audit/variation.md)。记 $c_{P,a}$ 为周期向上容量按细格计算再除以 $a^3$，$E_{P,a}=c_{P,a}-c_0\sum f_i$。

取实光滑周期一的零均值 $q$，在粗格取 $q_i=q(i/P)-P^{-2}\sum_k q(k/P)$ 和 $p_i=c_0+\delta q_i$。$\delta>0$ 足够小使 $p_i\ge c_0/2$。定义
$$
 \begin{aligned}
   D_{P,a}(\delta q)
      &=P^{-3}\max_{f\in\mathbb Z^{P^2}}
            \left[\delta\sum_i q_i f_i-E_{P,a}(f)\right],\\
   s(n)&=c_0^2\int_{\mathbb R^2}
       (1-\cos(2\pi n\cdot y))j(y)\,dy\asymp |n|,
                         \qquad n\in\mathbb Z^2\setminus\{0\}.
 \end{aligned}
$$
$D_{P,a}$ 就是原整格共轭 $P^{-3}c_{P,a}^*(p)$。有
$$
   \boxed{\quad
    \lim_{\delta\downarrow0}\limsup_{P\to\infty}
      \left|\delta^{-2}D_{P,a}(\delta q)
              -\frac12\sum_{n\ne0}\frac{|\widehat q(n)|^2}{s(n)}
      \right|=0 .
   \quad}                                                            \tag{2}
$$
设 $f$ 是任一最大图，将 $(f-\overline f)/(\delta P)$ 逐粗格胞延为单位环面上的常值函数 $v_{P,\delta}$。则
$$
     \lim_{\delta\downarrow0}\limsup_{P\to\infty}
             \|v_{P,\delta}-v_*\|_{L^2}=0,
   \qquad \widehat v_*(n)=\widehat q(n)/s(n)\ (n\ne0),
                  \quad \widehat v_*(0)=0 .                        \tag{3}
$$
可对全部最大图同时取上确界。

## 平滑周期高度

对周期一的实 Lipschitz 函数 $v$，设 $f_i=\lfloor\delta P v(i/P)\rfloor$。则
$$
 \begin{aligned}
   \limsup_{P\to\infty}
       \left|\frac{E_{P,a}(f)}{\delta^2 P^3}-\mathcal Q_j(v)\right|
                         &\le C_v\delta^\gamma,\\
    \mathcal Q_j(v)&=\frac{c_0^2}{4}
        \int_{\mathbb T^2}\int_{\mathbb R^2}
                     (v(x+y)-v(x))^2j(y)\,dy\,dx .
 \end{aligned}                                                       \tag{4}
$$
常数只需 $v$ 的一致上界与 Lipschitz 上界。粗格取整后填满细胞，除以 $R$ 的高度与直接在细格取整相差至多 $C_v/P$，由单调性及周期常数平移，按 $R^3$ 除回的余项相差 $O_v(P^{-1})$。这里 $\delta$ 固定后才送 $P$。

详述[二阶稿 (3)、(5)–(7)](../audit/variation.md)用于周期图的改动。用[体积余项 (3)](deficit.md)证明中的周期扫层**恒等式**，对 $x$ 只积一胞，不用该处的双侧常数比较。令 $A(x)=M-v(x)$，$M>1+\|v\|_\infty$ 固定。活动高度 $0<t<A(x)$ 对应额外柱高 $\delta(t-A(y))_+$。以 $u=A(x)-t$ 计，离 $x$ 至少 $cu$ 的各距离档上，柱高上盖为 $C_v\delta\min(r,1)$。因此该稿 (6) 的 $C_v\delta(1+\log_+(1/u))$ 仍适用。给定 $x$，把 $y$ 先截到半宽 $H$，远尾一致为 $O_v(\delta/H)$。这是对每个远档按高度 $C_v\delta R+1$ 的格胞计费再在 $R\to\infty$ 后求和，或先用 $C_v(\delta+1/R)/H$ 统一上盖。$u\ge\delta^{1/512}$ 的余下区域用该稿 (5)、(7) 的有限组比较与原参数，所需离零核极限仅为 (1)。$x$ 的积分域缩为单位胞，远尾首项统一为 $C_v\delta/H$，其它网格误差不增。小 $u$ 层由上述可积上盖支付。对 $t$ 积分得 $(v(y)-v(x))_+^2/2$，按周期平移与核的偶性得到 (4)。这一证明也容许 $v$ 在一致 Lipschitz 有界族中一致趋于给定函数，或先按容量平移的连续性固定 $v$。

## 凸性使平滑只降低费用

$p$ 的各坐标正，归一 $\max f=0$ 后，共轭的最大值由有限高度取得，见[双图共轭稿 (1)](../stationary/dual.md)。任一最大图满足 $p\in\partial c_{P,a}(f)$。由[振幅界 (8)](pressure.md)取 $q$ 范数指数为无穷，有
$$
           \operatorname{osc} f\le C_q\delta P,
             \qquad E_{P,a}(f)\le C_q\delta^2 P^3 .                \tag{5}
$$
后式用零图为竞争者。整格费用的凸延拓可取
$$
       \overline E(w)=\int_0^1 E_{P,a}(\lfloor w+t\mathbf1\rfloor)\,dt .
$$
其凸性由[障碍稿 (1)](../stationary/floor.md)的整胞支撑面论证。故按任意概率权把水平平移后的 $f$ 平均，$\overline E$ 不增加。共同竖直实平移不改变 $\overline E$。

取 $\rho_\epsilon$ 为单位环面上非负光滑近似恒等核，支撑半宽 $\epsilon$。$v_{P,\delta}*\rho_\epsilon$ 在各粗格点的取值正是按相同概率权平均水平平移后的离散高度再减均值、除以 $\delta P$。因 (5)，每个固定 $\epsilon$ 下这些函数有一致 Lipschitz 界。对平滑值应用 (4)，实延拓与整数下整只差 $O(P^2)$ 的原单位费用，故
$$
  \frac{E_{P,a}(f)}{\delta^2 P^3}
       \ge \mathcal Q_j(v_{P,\delta}*\rho_\epsilon)
                  -C_{q,\epsilon}\delta^\gamma-o_{P\to\infty}(1).
                                                                        \tag{6}
$$
余量在固定 $\delta,\epsilon$ 后使用。可用等度连续族抽出一致极限处理 (4) 的参数，$\mathcal Q_j$ 的对角部由 Lipschitz 和 $|y|^{-3}$ 上盖一致可积。

## 极值和极值图

平滑核取偶。线性项除以 $\delta^2P^3$ 等于 $\int q(v_{P,\delta}*\rho_\epsilon)$ 加 $O_q(\epsilon+P^{-1})$，用 (5) 和 $q$ 光滑即可。因此 (6) 给变分上盖。反向对任意光滑 $v$ 的整数取整用 (4)，先送 $P$ 再送 $\delta$。最后 $\epsilon\to0$，所求极限为
$$
           \sup_v\left(\int qv-\mathcal Q_j(v)\right).
$$
Parseval 给 $\mathcal Q_j(v)=\tfrac12\sum_{n\ne0}s(n)|\widehat v(n)|^2$。由 $j\asymp|y|^{-3}$ 得 $s(n)\asymp |n|$，故 $v_*$ 是均值零类中的唯一极大点，且光滑。得到 (2)。

为在 (3) 撤掉平滑，令 $g$ 是 $f$ 的最小 $1$-Lipschitz 上盖。由[体积余项 (1)、(2)](deficit.md)和 (5)，
$$
     \sum_i(g_i-f_i)+\sum_{i\text{ 一胞},\,j\ne i}
                       \frac{(g_i-g_j)^2}{|i-j|^3}
                                      \le C_q\delta^2 P^3 .
$$
两图归一后各自减均值，其差的 $L^1$ 范数至多 $C_q\delta$，上确界一致有界。对 $1\le |h|\le P/4$，将 $|g_{i+h}-g_i|^2$ 经 $i$ 附近半宽 $|h|$ 的所有中间站平均，再对 $i$ 求和，得到
$$
             \sum_i |g_{i+h}-g_i|^2
                        \le C_q |h|\delta^2 P^3 .
$$
非格点平移可分成相邻整格平移的加权平均。因此
$$
        \|v_{P,\delta}*\rho_\epsilon-v_{P,\delta}\|_2^2
                          \le C_q(\delta+\epsilon+P^{-1}).
$$
另一方面，在 (6) 的平滑函数上配方，最大值的损失至少 $c\|v_{P,\delta}*\rho_\epsilon-v_*\|_2^2$。用 (2)、(6) 的误差依次送 $P,\delta,\epsilon$，得 (3)。

(2) 识别的是每条切线的平壁核所给出的对偶二次型。它尚未证明不同切线的共轭读数相同。

## 一个频率的反演

取 $q(x)=\cos(2\pi n\cdot x)$，$n\ne0$。式 (2) 的极限就是 $1/(4s(n))$。允许把同一条细格尺度列 $R$ 换成 $\lfloor tR\rfloor$，$t>0$ 为有理数。可直接取该数为新周期、放大倍数一。按 (1)，新核为 $j_t(y)=t^3j(ty)$，所以新答案为
$$
                       \frac1{4t\,s(n/t)},                          \tag{7}
$$
其中 $s(\xi)$ 用相同积分定义在 $\mathbb R^2$ 上。这些读数决定 $j$。确实它们给出 $s$ 在稠密集上的值，$s$ 连续。对任意避开零的偶实光滑紧支测试 $\phi$，采用相位 $2\pi$ 的 Fourier 变换有
$$
             \int \phi(y)j(y)\,dy
                   =-c_0^{-2}\int \widehat\phi(\xi)s(\xi)\,d\xi .
$$
交换积分的绝对上盖来自 $s(\xi)\le C|\xi|$ 与 $\widehat\phi$ 快降，常数项用 $\phi(0)=0$。因 $j$ 偶且离零连续，这给出逐点唯一性。这里识别的仍只是一份平壁核。
