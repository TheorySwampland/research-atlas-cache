# 同一份差报告中的两个正响应

最近邻三维 Ising 临界零场自由态。各用[题面真实单位](../field.md)，在单位体立方 $D$ 内读取独立的 $X=X_R,Y=Y_S$，允许任意实格距列。用共同细分格胞的归一指标坐标，每个信号坐标为正数乘一枚自旋。固定非零非负 $g\in C_c^\infty(D)$，记 $L$ 为相应的线性读数，$w$ 为其坐标向量。令
$$
       M=L(X+Y),\qquad
       D_t=\sqrt t(X-Y)+G,\qquad S_s=\sqrt s(X+Y)+G' ,
$$
两份高斯均为独立的标准白噪声。只用报告的单时刻后验，不选输运计划。结论引用[固定盒密度 (4)][density]、[单层观测的 Poincaré 界][poincare]及[分离矩解析性](../field.md)，保留这些输入的核验状态。

## 精度和非负性

在 $0\le s\le t$ 给出 $D_t,S_s$ 后，置
$$
   x_i=\operatorname{Cov}(M,X_i\mid D_t,S_s),\qquad
   y_i=\operatorname{Cov}(M,Y_i\mid D_t,S_s).
$$
均为非负数。确实两层先验只新增任意实场与 $(t-s)X\cdot Y$，自身平方是常数。记
$$
 \begin{aligned}
 F(t,s)&=E\operatorname{Var}(M\mid D_t,S_s),\\
 A(t,s)&=E\sum_i(x_i+y_i)^2,\qquad
 B(t,s)=E\sum_i(x_i-y_i)^2 .
 \end{aligned}
$$
有限格上有
$$
 \boxed{\qquad
    -\partial_t F=B,\qquad -\partial_s F=A,\qquad
    A-B=4E\sum_i x_i y_i\ge0 .
 \qquad}                                                        \tag{1}
$$
给定一路后继续增加另一路精度，以原先验中对应的和或差作固定信号。条件均值鞅的系数即条件协方差，取括号给出 (1)，在零精度取右导数。这里即使观测信号的平方随配置改变，[创新公式][innovation]仍适用，或用新增标准高斯报告作二阶展开。真实场外的自旋可先在零场有限宿主上计算，再耗尽。

## 固定一个精度即可区分全律

任意固定 $t>0$，沿 $R,S\to\infty$，设两层分别收敛至 $\mu,\nu$。则
$$
 \boxed{\qquad
            B(t,0)\longrightarrow0
         \quad\Longleftrightarrow\quad \mu=\nu .
 \qquad}                                                        \tag{2}
$$
只用一枚 $g$。同格时交换两层再同时翻号保持差报告，给 $x_i=y_i$。证明异格极限的关键估计是，令 $V(t)=\operatorname{Var}E(M\mid D_t)$，则
$$
                  c_t V(t)\le B(t,0)\le C_t V(2t) .              \tag{3}
$$
常数只依赖盒子与固定精度。

设 $m_t(d)=E(M\mid D_t=d)$。高斯求导给 $\nabla m_t=\sqrt t(x-y)$。按两层各自强度 $2t$ 的独立报告取归一差，恰为 $D_t$。两路报告各自有统一 Poincaré 界，张量化后给 (3) 左式。

为证右式，先证后验的确定性界
$$
       \|\operatorname{Cov}(X-Y\mid D_t)\|_{\rm op}\le C_t .       \tag{4}
$$
给定任一报告值，用 [Ding–Song–Sun 实场比较][dss] 将每对自旋的非负协方差上盖到只有层间键 $tX\cdot Y$ 的零场图。于是给单位向量 $u$，左边的相应二次型至多为
$$
 \frac{E\big[(|u|\cdot(X+Y))^2 e^{t X\cdot Y}\big]}
      {E e^{t X\cdot Y}}\le C (E e^{2t X\cdot Y})^{1/2}.
$$
期望取原来的独立零场先验，分母至少一，四阶矩用 Wick 与二点核行和。末项有统一上盖，因为重叠指数矩就是两份强度 $2t$ 的单层报告密度在白噪声下的内积，各自用[固定盒估计 (4)][density]。该步不要求 $t$ 小。

现在耦合 $D_t=(D_{2t}+G'')/\sqrt2$，$G''$ 独立。对 $D_t$ 求导还有
$$
    \nabla m_t=\sqrt2\,\operatorname{Cov}(m_{2t}(D_{2t}),D_{2t}\mid D_t).
$$
给出信号及 $D_t$ 后，$D_{2t}$ 的条件噪声方差为 $I/2$，条件均值为 $D_t/\sqrt2+\sqrt{t/2}(X-Y)$。故 $\operatorname{Cov}(D_{2t}\mid D_t)$ 的算子范数由 (4) 控制。沿梯度单位方向用条件 Cauchy 不等式，再积分即得 (3) 右式。

### 同律时的强收敛

用 $p_R$ 记一路强度 $4t$ 报告相对白噪声的密度，$q_R$ 记在同一生成实验中另乘 $L(X)$ 后的有号密度。两者在同一白噪声空间上均沿场收敛列强收敛于 $L^2$。第一项是[固定盒密度稿][density]。第二项的第 $n$ 阶混沌核为
$$
             \frac{(4t)^{n/2}}{n!}\,E[L(X)X^{\otimes n}].
$$
用该稿的 $n+1$ 阶核强收敛，收缩一个 $g$ 槽即可。尾部的平方范数用强度 $8t$ 下的 $p_R$ 的相应 $n+1$ 阶平方范数乘
$\|g\|_2^2(n+1)2^{-n}/(8t)$ 上盖。

差报告 $D_{2t}$ 的有号密度由
$q_R\otimes p_S+p_R\otimes q_S$
在白噪声乘积空间上条件投影到归一差得到。若 $\mu=\nu$，极限在交换两路再同时翻号下为奇，故该投影强趋零。这使 $E|m_{2t}(D_{2t})|$ 趋零，四阶矩由条件 Jensen 一致有界，遂得 $V(2t)\to0$。

### 一枚正窗的方向导数

反过来若 $V(t)\to0$，对任意实 $f\in C_c^\infty(D)$，将条件均值与 $\exp(\langle f,D_t\rangle/\sqrt t)$ 配对，后者二阶矩由 Wick 一致控制。积掉高斯，分开两层，再用翻号对称，得到
$$
       \partial_g(K_\mu-K_\nu)(f)=0,\qquad
       K_\mu(f)=\log E_\mu e^{X(f)} .
$$
因而 $K_\mu-K_\nu$ 在沿 $g$ 的平移下不变。取开球 $U\Subset D$ 使 $g$ 在其上有严格正下界。对支于 $U$ 的实光滑窗 $f,h$，当 $l$ 足够大时 $lg+f\ge lg/2$ 且 $|h|\le C_h g$。逐项用 FKG、GHS 协方差单调性和磁化凹性，有
$$
 0\le \partial_h^2 K_\mu(lg+f)
    \le C_h^2\,\partial_g^2 K_\mu(lg/2)
    \le (2C_h^2/l)\partial_g K_\mu(lg/2)=o(1).                     \tag{5}
$$
这些不等式先在格上对相应的格胞积分权使用，再固定 $l$ 取极限。末步只需正场次线性。具体取 $b<3/4$ 如[滑动幂 (1)](../field.md)，$r=l^{-1/(3-b)}$。以每个站点为中心取物理半径 $r$ 的盒，盒外全钉正，撤去盒内场时，真实单位磁化至多 $C r^{-b}$，由[正臂界][arm]。再加回盒内场，用实场二点上盖和零场二点核的盒内行和，增量至多 $Cl r^{3-2b}$。两项均为 $O(l^{b/(3-b)})$，积分对 $g$ 仍成立。格距极限在 $l$ 固定时先取。

同理适用于 $\nu$。由平移不变性和 (5)，差的 Hessian 在 $U$ 内所有测试上为零。两份对数矩母函数均为偶且原点为零，于是在 $U$ 上相等。最后由[互异点解析延拓及无接触项](../field.md)得到全部空间上的同律，证明 (2)。

## 高精度的历史损失

以下取整数 $S=kR$，与[正鞅 (7)](../martingale.md)相同的精度范围。这里的 $D_T/\sqrt T$ 噪声方差为 $1/T$，相当于该稿的时间 $2T$。若 $g$ 按单位质量取，并令细胞权先在粗胞中平均，按[正鞅稿 (8) 后的树估计](../martingale.md)，$M$ 有一份只依赖 $D_T$ 的预测，均方根误差至多 $C_\epsilon e^{-c_\epsilon H_\epsilon(R,k)}$。换回原来 $g$ 的精确权只引入 $O(R^{-1})$ 的均方根误差，由二点行和，且 $H_\epsilon\le\log R$。因此
$$
 \boxed{\quad
  \int_0^T \frac{B(t,0)}{F(t,0)}\,dt
    =\log\frac{F(0,0)}{F(T,0)}
    \ge c_\epsilon H_\epsilon(R,k)-C_\epsilon .
 \quad}                                                         \tag{6}
$$
$F(0,0)$ 一致有正下盖，因为有一块固定内球上 $g$ 严格为正。这里 $H_\epsilon$ 为[弱键 (5)](../contact.md)中的失配历史。对积分用其末节的两档上盖即可得 C。

也可在两种精度间沿等值线计价。令 $t_0>0$，从 $s(t_0)=t_0$ 出发，解
$$
        s'(t)=-\frac{B(t,s(t))}{A(t,s(t))}\in[-1,0].             \tag{7}
$$
有限表上 $F$ 严格正，因 $w\cdot(x+y)=\operatorname{Var}(M\mid D_t,S_s)$，故 $A\ge F^2/\|w\|_2^2>0$。也可直接反解严格递减的 $s\mapsto F(t,s)$。在 $s$ 到达零以前，$F(t,s(t))=F(t_0,t_0)$，从而 $F(t,0)\ge F(t_0,t_0)$。右边恰为两份独立单层强度 $2t_0$ 的剩余方差之和。这个数在每个固定 $t_0$ 都有一致正下盖。确实两份单层条件协方差 $C_j$ 的算子范数都由实场比较和零场行和控制在某个 $K$ 下，故沿对角线
$$
       -\frac{d}{dt}F(t,t)=2 E\sum_{j=X,Y}\|C_jw\|^2
                         \le 2K F(t,t).
$$
若历史长度无界，沿长度趋无穷的列，每一条从固定 $t_0$ 出发的等值线必在终时前耗尽 $t_0$。

(1) 只保证等值线的下降速度至多一，未控制它在全部大精度上的总下降。固定精度的 (3)–(4) 也没有关于 $t\to\infty$ 的统一常数。[确定性概率流的幂下界](../ode.md)针对普通一阶输运费用，本页 (6) 直接计预测误差。尚未得到所需的高精度上盖。

[density]: ../../20261211-tangent-uniqueness/entropy/mismatch.md
[poincare]: ../../20261211-tangent-uniqueness/entropy/density.md
[dss]: ../../20261211-tangent-uniqueness/box/posterior.md
[innovation]: ../../20261211-tangent-uniqueness/box/innovation.md
[arm]: ../../20261211-tangent-uniqueness/core/wired.md
