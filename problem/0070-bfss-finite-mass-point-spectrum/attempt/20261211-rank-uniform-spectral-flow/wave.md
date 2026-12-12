# 用双向超荷演化延拓任意有限阶局部列

这是[图延拓](extension.md) 的另一构造。允许慢变量和原物理变量各演化一小段时间，靠有限传播在支撑之间消去截断。每次只用一个固定超荷。不需要假设快投影在二阶以上的图域间接近酉算符。

## 记号与命题

采用[有序二分的局部条件 (1)](extension.md#局部命题)，$d=cR/(1+k)^2$，$R\ge (CN)^C$，$a$ 为其中的实规范不变乘子，$a_0$ 是其有序慢限制。下面也允许给定 $R^{-1}\le b\le1$，将前两阶微分上界放宽为
\[
 |a|\le1,\quad \|Da\|\le b,\quad
 \|D^2a\|_{\rm op}\le b^2 . \tag{1}
\]
取 $Q=Q_\alpha$，$Q_s$ 为同标签产品超荷。对整数 $p\ge2$，$u\in D(Q^p)$，令
\[
 m_{R,b,p}(u)^2=\sum_{j=0}^p b^{-2j}
     \|\mathbf1_{\{R/8<r<8R\}}Q^j u\|^2 .
\]
必要时把放宽壳改大固定倍数。以下 $m_u,m_v$ 指这个量。可取线性映射 $Z$ 到真二分产品空间，使
\[
 \boxed{\begin{aligned}
 &\left(\sum_{j=0}^p b^{-2j}\|Q_s^j Z u\|^2\right)^{1/2}
           \le C_p(1+k)^{2p} m_u,\\
 &|\mathfrak m_\alpha[u,a v]-
          \mathfrak m_\alpha^s[Z u,a_0 Z v]|
           \le C_p N^{C_p} b^{5/2} m_u m_v .
 \end{aligned}} \tag{2}
\]
若 (1) 的预算统一乘 $K$，第二个界乘 $K$，第一个界不变。第一行的目标列在 $|y|\le 8R$ 内有支撑。$P_N$ 仍记可增大的秩多项式。固定 $p$ 时随 $N$ 变化的系数只进入第二行。

## 构造

取[局部延拓](extension.md#一阶转移需要的范围) 的 $F,\zeta$，支撑的开关可在各缓冲区内作固定倍数的微调。取光滑非负概率密度 $\omega$，紧支撑在 $(-1,1)$。令
\[
 T=c_1\min(d,1/b),\qquad
 Z u=\int\omega(s) e^{isT Q_s}F\zeta e^{-isTQ}u\,ds .
 \tag{3}
\]
$Tb\le c_1$，$(Tb)^{-1}\le C(1+k)^2$。用有限传播及 $F$ 的压缩性，
\[
 \|F\zeta e^{-isTQ}Q^j u\|
       \le \|\mathbf1_{\{R/8<r<8R\}}Q^j u\|
       \le b^j m_u
       \qquad (|s|\le1) .
\]
$F$ 的输入只在 $\zeta$ 的支撑内使用。上式可在环境空间中先对放宽壳的指标函数放大固定宽度再取极限。对 (3) 在输出侧作用 $Q_s$，移成对 $s$ 的导数并分部积分。一项使 $\omega$ 求导并乘以 $i/T$，一项使输入乘 $Q$。迭代 $j\le p$ 次，每项费用至多 $C_p T^{-l} b^{j-l}m_u$，其中 $l\le j$。弱分部积分可先在 $Q_s^p$ 的测试核上做，再用自伴性确认输出域。即得 (2) 第一行，有限传播还保证所述支撑。

## 局部一致性

记 $u(t)=e^{-itQ}u$、$f_u=F\zeta u$，$E=Q_sF-FQ$。由[一阶线性误差](linear.md#结论) 及超荷乘积公式，
\[
 \|E\zeta u(t)\|\le P_N R^{-3/2} b m_u,\qquad
 \|E\zeta Q u(t)\|\le P_N R^{-3/2} b^2 m_u ,
                    \qquad |t|\le T .
\]
故有强积分恒等式
\[
 e^{itQ_s}F\zeta e^{-itQ}u-f_u
    =i\int_0^t e^{i\tau Q_s}
           \big(E\zeta+F[Q,\zeta]\big)u(\tau)\,d\tau . \tag{4}
\]
估计 $a_0$ 的支撑及其一个开邻域时，$F[Q,\zeta]$ 中隙及内径向截断的贡献由传播距离严格消失，外径向截断在 $|y|\ge3R$ 的部分同理。其余外径向部分要求快坐标 $|z|\ge\sqrt7 R$，只给 $P_N R^{-3}$ 乘 $[Q,\zeta]u(\tau)$ 的范数。理由与[延拓式 (7)](extension.md#用有限传播隔开二阶截断代价) 后相同。这个结论也可用于 $Q u(\tau)$。留下的源 $B(\tau)$ 因此有
\[
 \|B(\tau)\|\le P_N R^{-3/2} b m_u,\qquad
 \|B'(\tau)\|\le P_N R^{-3/2} b^2 m_u .
\]
这里快尾的分区与 $\tau$ 无关。$u(\tau)$ 作为形式域列有一阶强导数，足够应用 $E$。取 (4) 中这部分源的积分，再按 (3) 平均，得到全局产品形式域列 $e_u$，在 $a_0$ 的支撑邻域内等于 $Zu-f_u$，并满足
\[
 \|e_u\|\le P_N R^{-3/2} m_u,\qquad
 \|Q_s e_u\|\le P_N R^{-3/2} b m_u . \tag{5}
\]
第二个界把 $Q_s$ 作用在演化上改写成 $\tau$ 微分，用两个端点和 $B'$ 的积分，故未将产品微分算符作用于未经控制的误差列。由粗自旋形式界，$(f_u,f_v)$ 和 $(Z u,Z v)$ 在 $a_0$ 测试下至多相差 $P_N R^{-3/2} b m_u m_v$，不超过 (2) 的预算。

## 允许乘子在 $1/b$ 尺度变化

最后把[乘子传递](extension.md#乘子的传递) 的证明按 (1) 重计。$U_0=\zeta u$，$V_0=\zeta v$ 的 $0,1,2$ 阶超荷范数分别至多 $P_N m_u,P_N b m_u,P_N b^2m_u$ 及相应的 $v$ 界。平直切片中
\[
 \begin{aligned}
 &\||z|U_0\|\le P_N R^{-1/2}m_u,\qquad
   \||z|Q_\beta U_0\|\le P_N R^{-1/2} b m_u,\\
 &\||z|^2 U_0\|\le P_N R^{-1} m_u .
 \end{aligned}
\]
最后一个估计来自 $g^2 |z|^2\le C V_B$ 及[胞内二阶动能计算](cell.md#曲率的第二个矩)。在 $Q_\beta U_0$ 上只有一阶图界，故对 $|z|^2 Q_\beta U_0$ 另用 $|z|\le 6R$ **会损失尺度**。以下不需要该操作。

令 $\widetilde a$ 为慢限制的提回。由环面不变性和中值定理，
\[
 |a-\widetilde a|\le C\min(b^2 |z|^2,b|z|),\qquad
 |\nabla(a-\widetilde a)|\le P_N b^2 |z| .
\]
所以 $v'=(a-\widetilde a)V_0$ 的范数至多 $P_N R^{-1} b^2 m_v$，而其超荷范数至多 $P_N R^{-1/2} b^2 m_v$，对打在 $V_0$ 上的超荷取单个 $|z|$ 的界。粗自旋界给原侧替换代价至多 $P_N b^{5/2}m_um_v$。

比较 $\widetilde a$ 两侧的自旋配对时，$(1-JJ^*)U_0$ 与 $(1-JJ^*)Q_\beta U_0$ 的范数分别至多 $P_N R^{-1/2} b m_u$ 和 $P_N R^{-1/2} b^2 m_u$。第二式用 $Q_\beta U_0$ 的形式图范数。$[Q_\beta,\widetilde a]-[Q_\beta^s,a_0]$ 的系数至多 $P_N b |z|/R$，其作用范数至多 $P_N b R^{-3/2} m_v$。快自旋标量乘投影列和超荷差分别给 $P_N R^{-3/2}m_v$ 和 $P_N R^{-3/2}b m_v$，见[线性误差 (4)](linear.md#用于选定线)。其余是一侧有快补、另一侧有超荷或 $O(b)$ 的项。每个误差至少带 $R^{-1/2}b^2$ 或 $R^{-3/2}b$，两者均至多 $b^{5/2}$。由自旋恒等式、(5) 即得 (2) 第二行。该证明已包含 $p=2$，更高阶只用于 (2) 第一行。
