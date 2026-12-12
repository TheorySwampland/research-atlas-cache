# 横动量相位在质量大端的速度与质量原子反测

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态任一实际磁切线的增广网，去真空。采用 t16y [共同谱带 (1)](../20261211-scale-rigidity/traceprobe/band.md)、[联合速度 (3)–(4)](../20261211-scale-rigidity/sphere/velocity.md)、[横相位 (1)–(3)](../20261211-scale-rigidity/sphere/intercept.md)、08 [两根传播 (1)](../20261211-ising-c4-08-even-spectrum/rotation/speed.md)、02 [质量演化 (3)](../20261211-ising-c4-02-entropy/ray/speed.md)和各自上游候选前提。最后的质量演化仅用于条件等号。与 08 讨论时已知在大质量端只保留横导数一般给不满。下文给出物理动量局部化的上盖、明确的补项和正质量原子上的严格损失。

## 三个断言

正质量上取适配光轴标架。记 $4ab=k^2+M^2,\ E=a+b$，$k$ 为横动量。$P_\lambda$ 是全部方向 $Q_n\le\lambda$ 的谱交投影，$Z=\sqrt P$，$x=k/(2\sqrt b)$，写
$$
    r=\sqrt b,\qquad m=M/(2r),\qquad \tau=m/r,\qquad
    W_t=e^{itx},\qquad
    L_t(c)=W_t^*\,{\bf1}_{2Z\le c t}\,W_t\quad(t>0).
$$
用 $\mathbf1_A$ 读 $a,b,k,M$ 的可测事件。对每个 $c>0$，有以下结论。

* 无额外前提有
$$
    \boxed{\quad L_t(c)\mathbf1_{\{\max(1,\tau)<c\}}
                    \longrightarrow \mathbf1_{\{\max(1,\tau)<c\}}
                                           \quad\text{强}.\quad}     \tag{1}
$$
* 若每个有界连续 $g$ 在内部空间上满足双向弹道式
$$
       e^{is M^2}g(\Lambda/|s|)e^{-is M^2}\longrightarrow g(2M)
                                     \quad\text{强},\quad |s|\to\infty ,
                                                                    \tag{2}
$$
则有
$$
   \boxed{\quad
      W_t^* g(2Z/t) W_t\longrightarrow g(\max(1,\tau))
                                     \quad\text{强} .
         \quad}                                                      \tag{3}
$$
式 (2) 正是 t16y [曲率稿 (2)](../20261211-scale-rigidity/sphere/curvature.md)所加前提，02 的整未来锥标准性足够。未在所有实际切线上证明它。
* 若有正质量原子 $M=M_0$，则其上每个 $\tau>1,\ x\ne0$ 的点都有相对开邻域 $U$ 与常数 $c<\inf_U\tau$，使
$$
          \boxed{\quad L_t(c)\mathbf1_U\longrightarrow
                      \mathbf1_U\quad\text{强} .\quad}              \tag{4}
$$
因而 (3) 的大端斜率本身即可排除全部正质量原子。这个条件反测没有断言实际质量有原子，也没有推断任意无原子质量都满足 (3)。$x=0$ 在物理 Hilbert 空间零测。

## 允许的有界乘子

对固定 $d\in\mathbb R,\ \sigma>0$ 取
$$
    F_\pm=\sqrt{(x+d r)^2+(\sigma r\pm m)^2},\qquad
    T_s=\cos(sF_-)+\cos(sF_+).
$$
根的平方为 $a+dk+(\sigma^2+d^2)b\pm\sigma M$。由 08 两根传播或 t16y 横相位稿 (2) 前的角向上盖，$T_s$ 把 $2Z\le L$ 的向量送入
$$
    2Z\le L+|s|\,C(d,\sigma),\qquad
    C(d,\sigma)^2=\lambda_{\max}
                  \begin{pmatrix}1&d\\d&d^2+\sigma^2\end{pmatrix}. \tag{5}
$$
横坐标换号只改非对角号。此式可对任意紧参数族使用，没有把两根各自当成保谱乘子。

以下使用局部实相位 $f(p)$，$p$ 为三个物理动量，工作于正质量锥内部的一块紧集。假设在该块每个 $p_0$ 都能取一组参数使
$$
        df(p_0)=\gamma\,dF_-(p_0),\qquad
                  |\gamma| C(d,\sigma)<c ,
                                                                    \tag{6}
$$
这里微分只须沿所考察的光滑壳，允许固定 $M=M_0>0$。根在该处满足 $0<F_-<F_+$。取足够小的块，使各参数连续有界、根光滑有共同导数界、严格不等式有一致余量。则 (1) 型结论对 $e^{itf}$ 及支在该块的向量成立。证明如下。

取三根线性无关的严格未来类时向量，令 $y_\nu=\sqrt{H_\nu}$，$H_\nu$ 为这三根的平移生成元。三个 $y_\nu$ 在区域内光滑且给动量坐标，在所取紧块上有共同正下界。取非负偶 Schwartz 函数 $\varphi$，Fourier 支在 $(-2\pi,2\pi)$ 内紧，且
$\sum_{l\in\mathbb Z}\varphi(y-l)=1$。例如取更小频带的实偶函数平方后归一化，周期和由 Fourier 系数即得。置 $N=t^{2/3}$，用有限个正整数三元组 $j$ 对应的
$$
    \eta_j(p)=\prod_{\nu=1}^3
       \left(\varphi(N y_\nu-j_\nu)+\varphi(N y_\nu+j_\nu)\right)
$$
作近似单位分解。保留 $j/N$ 到目标块在 $y$ 坐标中的像距离不超过 $t^{-3/5}$ 的项。每一乘子由三个紧频偶窗组成，按平方根传播给 $2Z$ 增宽至多 $C N$。全部保留项非负，和在全正能锥至多一，在目标块上一致趋一。且目标块上距离超过 $2t^{-3/5}$ 的项之和一致趋零，由 Schwartz 尾求和即可。

每个保留项选目标块内最近点 $p_j$，按 (6) 选参数。要以真正保谱的乘子实现 $e^{it\gamma F_-}$ 的一支。选固定小 $\Delta>0$，使
$e^{i\Delta F_-(p_j)},e^{-i\Delta F_-(p_j)},e^{i\Delta F_+(p_j)},e^{-i\Delta F_+(p_j)}$
四个点有共同正间隔。对 $T_{t\gamma+l\Delta}$，$l=0,1,2,3$，在 $p_j$ 按这四个点作 Vandermonde 反演，留下第一指数系数一，其余三项零。组合 $B_{j,t}$ 在全部物理锥上有一致模上盖，在距 $p_j$ 足够近的点有
$$
              B_{j,t}(p)=e^{it\gamma F_-(p)}+O(|p-p_j|).
$$
因为改变的只是四个固定短移乘子，长时相位均为模一。于是
$$
        A_t(p)=\sum_j\eta_j(p)\,
              e^{it(f(p_j)-\gamma_j F_{-,j}(p_j))}\,B_{j,t}(p)
$$
有整体一致范数上盖，在目标块上与 $e^{it f(p)}$ 一致相差 $o(1)$。事实上每个近项的相位误差是 $O(t\,t^{-6/5})$，远项由统一快降去掉。固定质量壳时，$p,p_j$ 都在同一光滑壳，故只须切向一阶匹配。

固定 $v\in\mathscr B$，由各项支撑的共同上盖，$A_t v$ 对充分大 $t$ 在 $2Z\le ct$ 内。对支在目标块的 $u$ 先以固定 $v$ 在普通范数逼近，误差由 $\sup_t\|A_t\|$ 支付。再令逼近误差趋零，得到 (6) 后的断言。不要求 $v$ 落在目标块，也不要求 $v$ 与 $u$ 同属一条质量壳。

## 首项上盖与质量原子

先取 $x\ne0$。在任一给定点取 $d=0,\sigma=\tau,\gamma=\operatorname{sgn}(x)$。因 $\sigma r-m=0$，在三个动量变量上都有 $dx=\gamma\,dF_-$。此时 $C(0,\sigma)=\max(1,\tau)$。用 (6)，紧块穷尽和 $x=0$ 零测得 (1)。

现在固定 $M_0>0$，令 $\tau>1$。保持 $x$ 微分的同时只需消去 $r$ 导数。取 $\sigma=\tau-\epsilon>1$，使 $d$ 满足
$$
             dr(x+dr)=m^2-\sigma^2r^2,\qquad
                   \gamma=F_-/(x+dr) .
$$
选择 $d\to0$ 的实根。因 $m=M_0/(2r)$，
$\tfrac r2\partial_r F_-^2=dr(x+dr)+\sigma^2r^2-m^2=0$
在所选点成立，式中微分时参数固定。$x$ 导数也恰给 (6)。此时 $d=O(\epsilon),\ |\gamma|=1+O(\epsilon^2)$。矩阵 (5) 的最大特征值在 $d=0$ 时简单且是 $d$ 的偶函数，故
$$
             |\gamma|C(d,\sigma)=\tau-\epsilon+O(\epsilon^2)<\tau .
$$
选定足够小的 $\epsilon$，在邻近点连续选取参数，将邻域缩到留有一致正余量。即得 (4)。这处严格改善利用了固定壳上没有独立的质量微分。

## 反轴上的两份导数

不加 (2) 时，单用原轴 $2\sqrt{Q_n}$ 即得 $c<1$ 时 $L_t(c)\to0$ 强，因为
$$
       W_t^*\,4Q_n W_t/t^2
                         =(1+D_x/t)^2+4b\Lambda^2/t^2
$$
在共同谱上趋一。这里 $D_x=-i\partial_x$。现假设 (2)。转到相反轴，以 $a>0$ 为外纵变量，横向取原来的 $k$，符号反转不影响平方。此时相位与反轴的荷为
$$
           x=\frac{\sqrt a\,k}{\sqrt{k^2+M^2}},\qquad
           Q_{-n}=a(-\partial_k^2+\Lambda^2).
$$
$\Lambda$ 在这份表示中采用反轴标架。换轴含静止自旋酉，仍与标量相位交换。两个导数恰有
$$
        2\sqrt a\,\sqrt{|\partial_k x|^2+|\partial_M x|^2}
                  =\frac{2aM}{k^2+M^2}=\tau .                       \tag{7}
$$

说明为何两项在同一个强极限内实现。对固定 $a,k$，$k\ne0$，把 $x$ 看作 $M$ 的函数 $f(M)$。式 (2) 蕴含
$$
         e^{-it f(M)} g(\Lambda/t)e^{it f(M)}
                           \longrightarrow g(|f'(M)|)              \tag{8}
$$
对有界连续 $g$ 强成立。给出换相位的理由。在任意正紧质量段每个点 $M_0$，取 $c_0=f'(M_0)/(2M_0)$。在一小段上令 $f(M)=c_0 M^2+h(M)$，其中 $h$ 可延拓为实偶光滑紧支函数且 $\|h'\|_\infty<\epsilon$。允许加一个常数相位，取余项在 $M_0$ 为零再以小窗截断即可。$e^{it h(M)}$ 在长度上可用宽 $2\epsilon t$ 的算子作算子范数 $o(1)$ 逼近。确实对 $e^{it h}-1$ 的 Fourier 变换，在 $|\xi|>2\epsilon t$ 用固定紧支窗及非驻相分部积分给一次尾 $o(1)$，所余偶变换只用 $\cos(\xi M)$ 在长度上的速度一。这里 $\epsilon$ 先固定。

取 $g$ 一致连续。把长度正轴按 $2\epsilon t$ 分块，上述近似算子只连接相邻固定块，故它与 $g(\Lambda/t)$ 的交换子范数至多为模连续度 $C\omega_g(6\epsilon)+o(1)$。为避免对许多小质量段分别支付这个误差，也可直接比较阈值。给定 $u$ 支在 $|f'|\le d$ 的正紧段内，拆成有限个上述小段，每段有 $2|c_0|M\le d+\epsilon$。先用 (2) 使超出 $(d+2\epsilon)t$ 的质量趋零，再用 $e^{it h(M)}$ 的有限宽，使超出 $(d+5\epsilon)t$ 的部分趋零。固定有限分解可以逐项取极限。对 $|f'|\ge d$ 同理控制 $(d-5\epsilon)t$ 以下部分。依次去质量段和余量，连续函数按区间逼近即得 (8)。当 $c_0=0$ 时原来长度除以 $t$ 自身强趋零，按有界函数演算读。

逐 $a,k$ 积分用支配收敛。另一方面，横动量微分算子的共轭缩放强预解趋 $\partial_k x$，由其平移群上的相位差商及强连续性即得。共轭前 $-i\partial_k$ 与 $\Lambda$ 强对易，同一共轭后的两份函数演算各自强收敛，故同时用乘积和有界连续联合演算合法。由 (7) 得 $W_t^*g(2\sqrt{Q_{-n}}/t)W_t\to g(\tau)$。若只留横动量项，所得速度是 $\tau M/\sqrt{k^2+M^2}$。

因为 $2Z\le ct$ 的谱空间同时包含于两根轴的相应低谱，$L_t(c)$ 在 $\max(1,\tau)>c$ 的向量上强趋零。结合 (1)，在 $c\ne1$ 的所有连续门槛上获得投影极限，$\tau$ 的各正水平集对外变量零测。即得 (3)。同理对任意有界连续函数。结论没有涉及 $2Z-t\tau$ 的次阶误差。

**核验范围。** 已核两根余弦的共同速度、局部相位拼合的全锥一致有界性、质量壳切向消项和弹道式的变相位。无条件首项下盖在 $\tau>1$ 区间仍有质量项待解，不能直接从横动量方向的微分补足。
