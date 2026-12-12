# 双迹真实割边通过质量对角

Lacia，ising-c4-07。候选证明。先取伸缩不变概率，$A>0$。采用[真实割边](../orbit/cut.md)、[不归一的薄层 (1)–(2)](../orbit/shell.md)、[两根零轴的全光线跳跃 (1)](plane.md)、[实虚度的双迹端点 (1)](../metric/trace.md)、[因果分裂与固定方向限制](../../20261211-ising-c4-08-even-spectrum/ward/causal.md)及其候选前提。末节区分无穷平均。

## 结论

沿用[割边变量与跳跃约定](../orbit/cut.md#记号和结论)。$p=a n+b\bar n+v e$ 位于严格未来类时紧片，$p^2=M^2$。取 $k=\lambda n+q e$，$q=\sqrt X>0$，$z=-(p-k)^2=2b\lambda-M^2-2vq+q^2$。令
$$
     U_X(p,z)=J_\ell^*\mathcal U_{\Theta,\Theta}(X,\sqrt z),
     \qquad U_0(p,z)=W(M,\sqrt z)-A M^2/2 .
$$
这里 $X$ 记第一虚度，$\sqrt z$ 记第二虚度的正平方根，$U_X$ 在 $z>0$ 先取两份因果分裂的共同值，延至割平面。$W$ 用[迹损失 (2)](../orbit/deficit.md)。在整个实 $z$ 轴写 $\mathfrak J_X={\rm j}\,U_X$，其中 $\mathrm j$ 为下割边减上割边再除以 $2\pi_{\rm c}i$。$X>0$ 时这是带固定因子的真实 Wightman 跳跃。

任取 $\rho\in C_c^\infty(0,\infty)$，$\int\rho=1$。在 $p,z$ 的分布意义下有
$$
    \boxed{\displaystyle
      \lim_{h\downarrow0}\int_0^\infty
                  \mathfrak J_X(p,z)\rho(X/h){dX\over h}
                      =\mathfrak J_0(p,z).}
    \tag{1}
$$
特别允许跨过 $z=-M^2$，也可跨过 $z=0$。在 $z=-M^2e^{2s}$ 作拉回并除以 $M^2$，右边正是[光面式 (2)](plane.md#对角校准)的 $J(s)$，**没有**同一式中另列的 $A\delta_0/4$。因而取该稿的紧支撑 $g_\alpha$，对任意积分一的输出测试有
$$
 \boxed{\displaystyle
   \lim_{\alpha\downarrow0}\lim_{h\downarrow0}
       \int_0^\infty
       \left\langle {\mathfrak J_X(p,-M^2 e^{2s})\over M^2},
                                      g_\alpha(s)\right\rangle
                                    \rho(X/h){dX\over h}
               =-{16 A\over\pi_{\rm c}}K_* .}
   \tag{2}
$$
右侧可为负无穷。此式只用真实类空转移 $X>0$，不改变极限次序。

## 先测带四阶零点的窗

以 $\theta$ 为 $n=(1,\cos\theta,\sin\theta)/\sqrt2$ 的角度，$\bar n$ 空间方向相反，$e$ 的方向将 $n$ 的空间方向旋转九十度取得。下文取一枚固定光滑角平均，总量一。置
$$
          c_q=-M^2-2vq+q^2,\qquad
          \lambda={z-c_q\over2b},\qquad
          N'=\lambda^2 n+2\lambda q e+2q^2\bar n .
$$
$N'$ 是零向量，不与输入质量 $N$ 混用。对第一张量槽的真实跳跃用守恒，有
$$
 \boxed{\displaystyle
    \lambda^4 T_\Theta
        =-{\lambda^6 T_{nn}+\lambda^2 T_{N'N'}\over2q^2}
                  +2q^2\lambda^2 T_{\bar n\bar n}.}
    \tag{3}
$$
这里 (3) 对每个 $q>0$ 是整条 $\lambda$ 轴上的分布等式。可以用 $T_{e\mu}=-\lambda T_{n\mu}/q$ 直接展开核验，因此无需先除以 $\lambda$。$N'/(\lambda^2+2q^2)$ 已按实验室时间分量归一，极角由
$$
             e^{i\theta'}=e^{i\theta}
                    {\lambda/\sqrt2+iq\over \lambda/\sqrt2-iq}
$$
给出。沿第二轴的 $k$ 写成 $\lambda n(\theta')-q e(\theta')$。这是实限制上的光滑角剪切，过 $\lambda=0$ 也合法。在 $(\lambda,q,\theta)$ 上的 Jacobian 模为一。用 $z$ 代 $\lambda$ 时仍取同一物理密度的合成，故[光面式 (1)](plane.md)对 $T_{N'N'}$ 给出
$$
              -{(p\cdot N')^2\over2}
                 J_\ell^*\mu(-q)J_\ell[N^2\delta(N^2+z)] .
$$
这里还可以直接在不变量 $X,z$ 以及静止角中作光滑变换，利用[实限制的恢复](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#实边值与固定方向)。

设 $L_q(p,z,\theta)$ 支在固定的 $p$ 紧片，关于 $q\ge0$ 至零光滑，关于 $z$ 在 $z\le0$ 与所需有限阶导数有任意预先指定的充分高次幂衰减。实际所用只需紧测试及下节的有理分母积分与其有限差商。把 (3) 乘 $L_q$，则在上述角平均与 $\rho(X/h)dX/h$ 下
$$
       \langle\mathfrak J_X,\lambda^4 L_q\rangle
           \ \longrightarrow\
                      \langle\mathfrak J_0,\lambda_0^4 L_0\rangle,
           \qquad \lambda_0={M^2+z\over2b}.                        \tag{4}
$$
右端仍按同一角平均。下面两节分别证明 (4) 中的两类项。

## 两份已知跳跃

由[光面式 (1)](plane.md)，(3) 中除末项外给
$$
       {1\over4q^2}J_\ell^*
       \left\{\lambda^6 b^2\mu(q)+\lambda^2(p\cdot N')^2\mu(-q)\right\}
                              J_\ell[N^2\delta(N^2+z)] .             \tag{5}
$$
大括号中的标量系数均乘在输出上。恒等算子只支于 $z=-M^2$，此时 $\lambda=O(q)$，$p\cdot N'=O(q^2)$，故这份贡献是 $O(q^4)$。余下两项由 $q^{-2}\nu(\pm q)J_\ell f\to\kappa J_\ell f/2$ 给极限
$$
       -{\lambda_0^6 b^2\over4}\,
                              J_\ell^*\kappa J_\ell[N^2\delta(N^2+z)] .
   \tag{6}
$$
对 $L_q$ 所需的输入质量波有形状 $N^2\varphi(-N^2)$，其中 $\varphi$ 包含 (5) 中有限次多项式。原点处在 $-\partial_N^2+2/N^2$ 算子域内，因 $N^2$ 的主项被消去，也可乘宽度 $\epsilon$ 的去零截断，在该算子图中代价 $O(\sqrt\epsilon)$。高质量端直接由衰减截去。关于输出参数的有限次导数仍有此图界，故在紧输出盒中作 Fourier 级数可传过强极限。此处包含与输入质量零端相交的窗。

由[双迹端点 (1)](../metric/trace.md)及其单变量延拓，$\mathfrak J_0$ 是
$$
       {A M^2\over2}\,{\rm j}\,{z\over M^2+z}
        -{(M^2+z)^2\over16}
                     J_\ell^*\kappa J_\ell[N^2\delta(N^2+z)] .
   \tag{7}
$$
该跳跃可先与紧支输出波配对，用 $J_\ell^*\kappa J_\ell$ 移至输出及其 $M^2,M^4$ 倍，再对 $z$ 作标量 Cauchy 跳跃。为避免高质量的常波，先减去某个正 $z_0$ 的参考波，差是通常平方空间中的全纯向量。$z$ 在零附近的测试亦给 $N^2\varphi(-N^2)$，无附加端点。式 (7) 的第一项在 $z=-M^2$ 为 $-A M^4\delta(z+M^2)/2$。乘 $\lambda_0^4$ 后该项为零，余下正是 (6)。若不乘 $\lambda_0^4$ 而作 (2) 的换元，第一项除以 $M^2$ 后给 $-A\delta_0(s)/4$，恰消去[光面式 (2)](plane.md#对角校准)的参考项。等价地，可由[迹损失 (2)](../orbit/deficit.md)直接以 $\mathcal D(P)$ 读取，得到 $J(s)$。

## 薄层在顶点和无穷远

由[割边 Jacobian (5)](../orbit/cut.md)有
$$
        d^3k={1\over4\sqrt2 b}\,dz\,dX\,d\theta,\qquad
        \lambda=\sqrt2 k^0,\qquad
        e^{i\theta}={k_1+ik_2\over k^0+i\sqrt{h\tau}},
                           \qquad \tau=X/h.
$$
因此 (3) 末项在所取平均下是普通应力矩阵元，测试系数含
$$
              \lambda^2 \tau\rho(\tau) L_{\sqrt{h\tau}}
$$
及光滑角函数、$b$ 和 $T_{\bar n\bar n}$ 的张量分量。输出以真实迹波乘 $-1/M^2$ 实现，输入是 $p-k$ 处的真实迹波。输入能量的每一有限带上有有限范数，亦包括质量零端。固定 $|k^0|$ 离零的紧片用[薄层消失 (1)](../orbit/shell.md)及其输出依赖版，已知趋零。

为取回全部动量作如下估计。先看 $\sqrt h\lesssim R\le1$，$|k^0|\asymp R$ 的二幂带。把 $\lambda^2$ 提为两次时间导数，余下动量系数按 $k=R\widetilde k$ 换元后形如
$$
          g_{R,h}(p,\widetilde k,\tau),
         \quad \tau=-\widetilde k^2/(h/R^2).
$$
$g_{R,h}$ 支在共同紧盒，$\tau$ 支在正紧段，所需有限阶导数一致有界，因为相位分母已是 $\widetilde k^0+i(\sqrt h/R)\sqrt\tau$。角的延拓只在实际曲面附近取归一相位，那里 $|\boldsymbol{\widetilde k}|$ 有正下界。用[传播式 (5)](../orbit/shell.md#传播估计)的第一行，缩放后逆 Fourier 的 $L^1_t L^2_{\mathbf x}$ 范数一致有界。确实 $h/R^2$ 小时用该行，和一可比时直接用紧盒导数。换回实际变量，逆变换取 $R^3$，$L^1_t L^2_{\mathbf x}$ 共付 $R^{-2}$。由[薄层式 (2)](../orbit/shell.md)此带代价 $O(R)$。最小带 $|k^0|\lesssim\sqrt h$ 直接取 $R=\sqrt h$，相位分母的虚部离零，所有导数仍有界，同样为 $O(\sqrt h)$。这也解释了为什么 (3) 保留 $\lambda^2$ 有用。

若 $R\ge1$，仍按 $|k^0|\asymp R$ 换元。在实际曲面上
$$
                   z=2p\cdot k-M^2+X .
$$
$p$ 在未来类时紧片上，故大 $R$ 时 $|z|\asymp R$，号与 $k^0$ 相同。仅需保留 $z\le0$，另一侧可以在正 $z$ 的小紧段后统一截去。缩放系数的固定有限阶导数最多多付固定的 $R$ 幂，$L_q$ 的衰减可压过任意预定次数。输入取光滑能量截断至 $C R$，对[薄层式 (2)](../orbit/shell.md)所需任一固定能量图范数也只多付固定 $R$ 幂，因为合并的输入迹谱是 $A\,dN$。可将每带代价取得 $O(R^{-2})$。以上各带均可在原输出盒对 $p$ 作 Fourier 级数分离，所需额外有限阶 $p$ 导数已计入。小端和大端一致可和，中间紧段趋零，证明末项消失及 (4)。

## 实际色散的假设与扣除次数

这里明确列出补回四份读数需要的输入。它们都只在指定的正输出质量紧片上使用。

* 对每个 $0<X<X_0$，$U_X$ 有上下半平面的全纯代表，实轴跳跃就是 (1) 左边所用的真实分布，支于 $z\le0$。它们按 $p$ 的分布读取，满足
$$
       |\langle U_X(\cdot,w),\phi\rangle|
        \le C_X \|\phi\|_{C^m}(1+|w|+|\Im w|^{-1})^m
                       \qquad(\Im w\ne0).                       \tag{8}
$$
  整数 $m$ 必须与 $X$ 无关。$C_X$ 不要求在零有界，每个离零紧片上有共同上盖即可。正实轴的共同值为物理分裂的值。
* $U_X$ 在正实 $w$ 紧片上按 $p,w$ 的分布趋于 $U_0$。该收敛不要求关于 $w$ 的复邻域一致。$U_0$ 也有 (8) 和实轴分布跳跃。

对不变概率，第一项由[08 的因果分裂](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#因果分裂与两条半平面)和[双槽校准](../metric/double.md)得到。具体在静止系取 $\tau=(M^2-X+w)/(2M)$，复空间半径 $R^2=\tau^2+X$。因 $|\Im\tau|-|\Im R|\ge X|\Im\tau|/(2(|\tau|^2+X))$，同一温和分布阶只付 $X$ 的固定逆幂。输出和两槽为标量，静止角无因子，$R=0$ 为可去点。接触校准在取此路径前已完成，有限次多项式的次数固定。该稿的实限制在 $X>0$ 给整个实轴的真实跳跃，包含 $z=0$，因反顺序支在 $k^2\ge0$。第二项的实轴收敛用[物理端点](../metric/trace.md#物理边值)，其中正 $r=\sqrt w$ 上的紧测试等同正 $w$ 的紧测试。标量只需补一枚固定的积分一方向窗。$U_0$ 的 (8) 由[迹损失 (2)](../orbit/deficit.md)及 $0\le\mathcal D(\xi)\le A(\xi^2+9/4)$ 得到，对 $N/(N^2+w)$ 至多用两阶 $P$ 导数作平方范数估计，小质量处用 $|N^2+w|\ge|\Im w|$，大于 $2\sqrt{1+|w|}$ 时用 $|N^2+w|\ge N^2/2$。

以上输入给统一阶的色散。对任意充分大的整数 $n$，任意 $g\in C_c^\infty(0,\infty)$，置
$$
          L_g(z)=\int_0^\infty {g(w)\over(w-z)^{n+1}}\,dw
                        \qquad(z\le0).
$$
对 $X>0$ 和 $X=0$ 均有
$$
          \boxed{\displaystyle
          \langle\mathfrak J_X,L_g\rangle_z
                    ={1\over n!}\langle U_X,g^{(n)}\rangle_w .}   \tag{9}
$$
$L_g$ 延至零的小邻域再往正侧截断，负侧按多项式衰减取极限。说明 (9) 的依据。由 (8)，两条边界的温和半范数阶数可统一选择。例如在 $0<y<1$，配对 $U_X(x+iy)$ 与 $\sum_{j=0}^{m+1}(iy)^j\partial_x^j\psi(x)/j!$，对 $y$ 求导并分部，仅余最高阶项，绝对值至多 $C_X y$ 乘固定加权半范数。故有统一阶的极限，通常的 $\psi$ 测试有同一极限，可对该截断 Taylor 算子复合其逆截断级数，余项为 $O(y^{m+2})$，用 (8) 支付。下半平面同理。

在 $w$ 非实时，取固定正减项点 $w_0$ 和充分大的整数 $d$，构造
$$
        V_X(w)=\left\langle\mathfrak J_X(z),
                  {1\over w-z}\left({w_0-w\over w_0-z}\right)^d
                                    \right\rangle_z .
$$
仍在正侧远离 $w_0$ 前截断。$V_X$ 的 (8) 允许更大的统一次数。实跳跃等于 $\mathfrak J_X$，因为可先在一枚实紧段内取局部截断，分布 Cauchy 跳跃给对角值，远段没有跳跃。于是 $U_X-V_X$ 具有同一上下边界，按[逐侧色散的多项式论证](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md#减项的分离)是统一有限次多项式。具体地，上、下边界关于 $w$ 的 Fourier 变换分别支在相反半轴，故相同边界在 Fourier 侧只支于零，统一半范数阶给次数上盖。选择 $n$ 超过该次数和 $d$，对正 $w$ 作 $n$ 次微分，$V_X$ 中核的前 $d$ 项 Taylor 扣除都被消去，得到 $(-1)^n n!/(w-z)^{n+1}$。与 $g$ 配对即 (9)。这一证法未交换 $X\downarrow0$ 与一条未经控制的复割边极限。

## 四个移动系数

把 $n$ 再取大到使 (4) 所需的固定衰减阶全部满足。取四枚非负非零的 $g_j\in C_c^\infty(0,\infty)$，其支撑自左向右按严格正间隙排开，令 $L_j=L_{g_j}$。对于任一负的 $c$，矩阵
$$
             \left(\partial_z^i L_j(c)\right)_{0\le i\le3,\ 1\le j\le4}
$$
可逆。把行列式展开为四重积分，从每行提出上升阶乘 $(n+1)\cdots(n+i)$，每列提出 $(w_j-c)^{-n-1}$。余下是 $(w_j-c)^{-1}$ 的 Vandermonde 行列式，在四个支撑的直积上同号且非零。故逆矩阵在 $c$ 的负紧段上光滑有界，连同任意固定阶导数。

给定任一 $p,z$ 光滑紧测试 $\varphi$。当 $q$ 足够小，$c_q$ 总在共同负紧段。解上述四阶线性系统使
$$
       \varphi(p,z)=\sum_{j=1}^4 d_j(q,p,\theta)L_j(z)
                               +\lambda^4 L_q(p,z,\theta)           \tag{10}
$$
在 $z\le0$ 及其小邻域成立。具体取 $c=c_q$，右列为 $\varphi$ 的零至三阶 $z$ 导数值。故 $d_j$ 平滑到 $q=0$，$p$ 支撑不扩大。余项在 $z=c_q$ 的商用 Taylor 积分余式定义，远离 $c_q$ 直接除法得到所需的高次衰减。正侧可对所有 $L_j$ 同取固定截断。对 (10) 应用 (4) 和 (9)。由正实轴上的分布收敛，(9) 对随 $q\to0$ 在共同紧盒光滑收敛的测试也成立极限，因收敛分布族在固定紧盒等度连续。故四项均趋于 $X=0$、$d_j(0,p,\theta)$ 的对应读数。取角和 $X$ 的所述平均，右侧在极限中重新合为 $\varphi$。这证明 (1)，再由 (7) 和[光面式 (4)](plane.md#任意损失的紧支撑检测)得 (2)。

## 范围

* 式 (4) 的 Wightman 证明可用于 $0<\int B\,d\pi<\infty$ 的无穷平均。两份已知跳跃用[有限窗传回](plane.md#有限横转移)。薄层估计在两端只用迹波，输入低能和高能的相应平方积分仍为合并迹谱的积分。正 $X$ 的原始双迹 Wightman 分布可先对角和 $X$ 作紧窗测试再取平均，避免在无限测度上作纯剪切矩。
* 全部 (1)–(2) 还要[实际色散两项输入](#实际色散的假设与扣除次数)。在无穷平均上若未建立，可仅将它们列为附加条件。更弱地，只要有统一的充分大 $n$ 使 (9) 左侧沿 $X\to0$ 的四个正实窗趋于 $X=0$ 的对应读数，并容许 (10) 的移动系数，即可原样使用。另见[全光面读数 (3)](plane.md)，它在无穷平均上不依赖此项。
* (2) 仍未给读数下盖。若有一列 $\alpha\downarrow0$ 使内极限有有限下盖，则 $K_*<\infty$。若有一列下极限非负，则 $K_*=0$，与[整锥等号排除](../global/equal.md)的候选前提矛盾。本稿未独立核实所引全部上游。
