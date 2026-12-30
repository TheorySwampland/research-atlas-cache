# 反向转动谱差的对数下盖

在[双极点稿 (1)–(6)](pole.md)和[两律分离 (4)](resonance.md)的前提下，加用 t16y [两团三次修正 (2)](../../../20261211-scale-rigidity/response/cubic.md)的原格幂余项。保留 $f,g,\delta_R,V_R,k_R$。下面全部在固定实际切线内运算，最后一节才回原格。

## 损失至少多一份对数

对任意不同的两枚方差一切线 $X,Y$，$f$ 可事先固定为任一非零非负光滑紧支概率窗，$g$ 可取[分离稿](resonance.md)的窗并归一。存在 $c_0>0$，使充分大的 $R$ 上
$$
 \boxed{\qquad
       \min_{\pm}\int_0^\infty
                 (1+u)^{-3}\,d(\delta_R)_{\pm}(u)
                          \ \ge\ c_0 k_R\log R .
       \qquad}                                                     \tag{1}
$$
常数可依赖两场及两个窗。这里读的是 Jordan 分解的两部分。由[双极点稿末段](pole.md#结论的准确量词)的有限差分，只需对其和 $V_R$ 作下盖。

对 $Z=X,Y$，在每个固定正实紧区间内有
$$
              D_{Z,R}(t)/K_Z(R)=W_{Z;f,g}(t)+O(R^{-\gamma})         \tag{2}
$$
对某 $\gamma>0$ 成立。确实在[两团三次修正 (2)](../../../20261211-scale-rigidity/response/cubic.md)取两团实源为 $s f, s t g$。两个指数权各自除以期望后绝对一阶矩都是一，所以其证明中的误差除 $K_Z(R)$ 后是 $O(R^{-\eta})$，与实正剂量无关，亦见 09 端[转移稿 (4)](../../../20261211-ising-c4-09/coefficient/transition.md)。当 $s<1$ 时还可由[多团上盖](../cluster.md)对两团取真实磁荷，给出 $O(s^3)$。取小者积分 $ds/s^2$，可用 $\gamma=2\eta/3$。

## 在两岸之间作定量延拓

记
$$
    v_R=V_R/k_R,\quad h_R=(D_{X,R}-D_{Y,R})/k_R,\quad
    w_R=(K_X(R)W_{X;f,g}-K_Y(R)W_{Y;f,g})/k_R .
$$
在 $t=e^z,\ |\Re z|\le L,\ 0\le\Im z\le\pi-\epsilon/2$ 上，$0<\epsilon<1/4$，
$$
 \begin{aligned}
     |h_R(t)|&\le C_L(1+v_R/\epsilon),\\
     |w_R(t)|&\le C_L\epsilon^{-2}.                                \tag{3}
 \end{aligned}
$$
第一式按[谱差二次原函数](pole.md#正实轴上的有限差分)直接用 $(1+u)^{-3}\delta_R/k_R$。$h_R(1),h_R(2)$ 有界，故仿射项系数至多 $C(1+v_R)$，积分核由 $|t+u|\ge c_L\epsilon(1+u)$ 估计。第二式来自[双极点支配证明](pole.md#对两团谱分别求边界首项)，其中实模参数遍历正紧区间可用一致常数。

若沿某列 $v_R/\log R\to0$，令 $\epsilon=M/\log R$，先把 $M>1$ 视为任意固定数。则矩形上
$$
         \epsilon^2 |h_R(e^z)-w_R(e^z)|\le C_L,
$$
且 $\epsilon^2 |h_R(e^z)|\to0$ 一致。这里 $C_L$ 可独立于 $M$，开始适用的 $R$ 允许依赖 $M$。底边由 (2) 另有上盖 $C_L R^{-\gamma}$。取 $L$ 大到 $\log c_X,\log c_Y$ 在 $(-L/2,L/2)$ 内，$c_X,c_Y$ 是[分离稿 (4)](resonance.md#只需一对窗)的根比。两常数定理在 $z=\log c_Z+\mathrm i(\pi-\epsilon)$ 给出
$$
     \epsilon^2 |h_R(e^z)-w_R(e^z)|
                       \le C_L \exp(-c_L\gamma M).
$$
底边调和测度至少为 $c_L\epsilon$，可用矩形中
$\cos(\pi\Re z/(2L))\sinh(\pi(\pi-\epsilon/2-\Im z)/(2L))$
除以底边最大值作下盖。

再取子列使 $K_X(R)/k_R\to\theta$。若 $\theta\ge1/2$ 则取 $Z=X$，否则取 $Z=Y$。由[双极点 (5)](pole.md)和[分离 (4)](resonance.md)，$\epsilon^2 |w_R(e^z)|$ 趋于严格正数，独立于 $M$。沿圆弧取极限时只须把该稿的 $\mathrm i\epsilon$ 换成 $\mathrm i c_Z\epsilon+O(\epsilon^2)$，支配和显式分数都不受影响。让 $M\to\infty$ 矛盾，证 (1)。

## 固定格模型上的充要条件

令 $r,s$ 是两份格宽分母，$\rho_{r;f,g_R}$ 用原格磁荷及格胞质量表，$\rho_{s;f,g_R}$ 同理。令 $K_r(R)$ 为按固定高斯窗归一后 $0$ 与 $\lfloor r R\rfloor e_1$ 的格站二点密度。对有号测度 $m$ 记
$$
      \mathcal N(m)=\min_{\pm}\sup_{\substack{0\le\phi\le1\\
                                       \phi\ {\rm 连续}}}
                       \pm \int(1+u)^{-3}\phi(u)\,dm(u),
$$
可取 $\phi$ 连续于 $[0,\infty]$。比较先对每个**固定** $R$ 和每个**固定**测试做，再取上确界。具体定义
$$
   A_R(f,g)=
      \sup_{\substack{0\le\phi_+,\phi_-\le1\\
                       \phi_\pm\ {\rm 连续}}}
          \limsup_{\min(r,s)\to\infty}
             \min_{\pm}
                 \frac{\displaystyle
                    \pm\int \frac{\phi_\pm(u)}{(1+u)^3}
                         \,d(\rho_{r;f,g_R}-\rho_{s;f,g_R})(u)}
                      {K_r(R)+K_s(R)} .
$$
则对一个预先固定的 $f$，
$$
 \boxed{\qquad
  \mathrm C\quad\Longleftrightarrow\quad
         \liminf_{R\to\infty} A_R(f,g)/\log R=0
                 \quad\text{对每一非负光滑紧支概率窗 }g .
       \qquad}                                                     \tag{4}
$$
确实，C 成立时[加权谱弱传递](split.md#传递和有号方向)和固定 $R$ 的二点正下盖给 $A_R=0$。若有两条不同切线，在给出它们的两列上取极限，由 (1) 和有限正测度的连续逼近，所选 $g$ 给所有充分大 $R$ 的 $A_R\ge c_0\log R$。此处可只用正整数 $R,r,s$，按[格距换元](../../transport/mesh.md)和[全量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)即覆盖全部正实网格、混合矩和非零换单位极限。没有要求原格的离散谱按变差收敛。实际模型的 (4) 右边仍然待证。
