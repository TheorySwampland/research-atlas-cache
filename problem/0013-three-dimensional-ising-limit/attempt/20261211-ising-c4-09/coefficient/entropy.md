# 磁荷的对数积分与一个不必选场单位的判据

固定题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。所有切线均为固定探针方差归一后的实际切线，或另乘正常数。以下是以 [t13s 磁荷 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[t13w 多盒 (1)–(4)](../../20261211-scale-rigidity/response/addition.md)、[两窗磁荷三次式 (2)](../../20261211-scale-rigidity/response/cubic.md) 及其输入为前提的条件推导。取非负光滑紧支体窗 $f$，写 $m(f)=\int f$。用 $Q_X$ 表其中的远端磁荷。定义
$$
       E_X(f)=\int_0^\infty
                [t\,\mathbf1_{t\le1}m(f)-Q_X(tf)]\,\frac{dt}{t^2}.
                                                                    \tag{1}
$$
$E_X(0)=0$。此处 $E_X$ 表泛函，概率期望另写 $\mathbb E$。在原格上，用有限支撑非负站权 $\mu$、$m(\mu)=\sum_i\mu_i$ 和原格磁荷 $Q(\mu)=\ell(e^{\sigma(\mu)})/\mathbb E e^{\sigma(\mu)}$ 定义同式，记为 $E(\mu)$。

## 原格判据

对每个正实 $R$，令 $\mu_R^f(i)=\int_{(i+[0,1)^3)/R} f(x)\,dx$。固定任一非负光滑紧支概率窗 $p$。则
$$
 \boxed{\quad
 \text{Comparator C}\quad\Longleftrightarrow\quad
 \lim_{R\to\infty}\big[E(\mu_R^f)-E(\mu_R^p)\big]
       \ \text{存在于 }\mathbb R
       \quad\text{对每枚同类概率窗 }f .
 \quad}                                                            \tag{2}
$$
这里没有自由的实场剂量、场单位或先验尺度律。所需极限仍待证明。

## 归一化和传递

由磁荷的奇性、零点附近的一致解析性与 $D Q_X(0)[f]=m(f)$，小 $t$ 时被积方括号为 $O_f(t^3)$。大 $t$ 时，磁荷在固定盒内由远端泛函的 $L^1$ 上盖一致有界，因为指数权非负且可先归一为均值一。故积分绝对收敛。换元给
$$
       E_X(a f)=a E_X(f)+a\log(a)m(f),\qquad
       E_{a X}(f)=E_X(f)+\log(a)m(f),\qquad a>0.                  \tag{3}
$$
第二式用 $Q_{a X}(f)=a^{-1}Q_X(a f)$。第一式同样适用于原格。

设 $X_R(f)=u_R\sigma(\mu_R^f)$ 取固定探针单位。沿取到 $X$ 的任一实格宽分母列，
$$
               E(\mu_R^f)+m(f)\log u_R\longrightarrow E_X(f).      \tag{4}
$$
确实左边等于 (1) 中磁荷替作 $u_R^{-1}Q(tu_R\mu_R^f)$ 的积分。每个固定强度的收敛见 [磁荷传递 (3)](../../20261211-tangent-uniqueness/transport/charge.md)。同稿固定物理盒的格上 $L^1$ 上盖给大强度一致控制。小强度用该上盖及 Wick 指数矩传递，给共同圆盘上的有限维解析上盖，故奇 Taylor 余项对全部充分大 $R$ 一致。由支配收敛得到 (4)。

若 C 成立，方差一单位下只有一个极限，(4) 给 (2) 右边。反之若 (2) 右边成立，任意两条方差一切线 $X,Y$ 满足
$$
                      E_X(f)-E_Y(f)=c\,m(f)
                          \qquad(f\ge0),                           \tag{5}
$$
其中 $c=E_X(p)-E_Y(p)$。这一步先在概率窗相减，再用 (3)。下面证明 (5) 使两场同律至正常数。方差一再使常数为一。最后用[紧性、矩传递与单位换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)即可得 C 的全实格距收敛和任意确定正单位的非零弱切线比较。

## 远隔两窗

对 $f,g\ge0$ 令
$$
 B_X(f,g)=\int_0^\infty
  Q_X(tf)Q_X(tg)\,[Q_X(tf)+Q_X(tg)]\,\frac{dt}{t^2}.
$$
非零窗给出严格正有限值，由小强度正的一次项、单调性及大强度有界。写 $y=L e_1$，$K_X(y)$ 为二点密度。则
$$
 E_X(f+\tau_y g)-E_X(f)-E_X(g)
                  =K_X(y)\,[B_X(f,g)+o(1)]\qquad (L\to\infty).     \tag{6}
$$
对每个固定 $t$，用 [t13w 两窗式 (2)](../../20261211-scale-rigidity/response/cubic.md)。说明为何可积分。大强度时两枚指数权各除以自身均值，得到非负均值一的两份局部读数。[多盒式 (2)](../../20261211-scale-rigidity/response/addition.md) 的误差对读数稀有程度一致。用该式第一、二行，分子磁荷与两单项之和差 $O(d^2)$，分母与一差 $O(d^2)$，其中原格尺度比 $d^2$ 在传至 $X$ 时与 $K_X(y)$ 可比。因此除 $K_X(y)$ 后，对全部实 $t>0$ 有固定上盖。小强度再取固定小复圆盘，归一化指数权分母一致离零，绝对一阶矩一致有界。对实虚部分别使用同一多盒界，双盒分母也一致离零。于是除 $K_X(y)$ 后的差在复圆盘有共同上盖。它是奇函数，一次项因 $m$ 可加而消失，故在小实轴有 $C t^3$ 上盖。两段足以作支配收敛。所有格极限均先固定 $t,L$。

由 (5)，(6) 的左侧在 $X,Y$ 上相同。先固定一对非零窗，得到
$$
  d=\lim_{L\to\infty}K_X(L e_1)/K_Y(L e_1)
         =B_Y(f,g)/B_X(f,g)\in(0,\infty).
$$
再换任意窗，仍有 $d B_X=B_Y$。

## 极化与双 Fourier 变换

定义
$$
       T_X(f,g,k)=\int_0^\infty
                 Q_X(tf)Q_X(tg)Q_X(tk)\,\frac{dt}{t^2}.
$$
用 $f+\tau_z g$ 作 $B_X$ 的第一槽，减去 $B_X(f,k)+B_X(g,k)$，再令 $|z|\to\infty$，得到 $2T_X(f,g,k)$。确实磁荷按[多盒式 (4)](../../20261211-scale-rigidity/response/addition.md)点态趋于两项之和。由 GHS，$0\le Q_X(t(f+\tau_z g))\le Q_X(tf)+Q_X(tg)$，提供不随距离的可积上盖。故
$$
                               d T_X=T_Y .                         \tag{7}
$$

对非零非负窗 $f$ 置
$$
             q_{X,f}(s)=e^{-s/3}Q_X(e^s f).
$$
这是严格正的连续函数，在正无穷为 $O(e^{-s/3})$，负无穷为 $O(e^{2s/3})$。将 (7) 用于 $e^a f,e^b g,k$，除去 $e^{(a+b)/3}$，得到三重相关积分的等式。用 $\widehat q(\xi)=\int e^{-\mathrm i s\xi}q(s)\,ds$，对 $a,b$ 作双 Fourier 变换，得
$$
 \begin{aligned}
 d\,\widehat q_{X,f}(\xi)\widehat q_{X,g}(\eta)
                       \widehat q_{X,k}(-\xi-\eta)
 =\widehat q_{Y,f}(\xi)\widehat q_{Y,g}(\eta)
                       \widehat q_{Y,k}(-\xi-\eta).
 \end{aligned}                                                     \tag{8}
$$
全部交换由三份 $L^1$ 范数的乘积控制。取同一参考窗 $p$，零频处比值为 $d^{1/3}$。在零频小邻域取
$$
           A(\xi)=\widehat q_{Y,p}(\xi)/
                          (d^{1/3}\widehat q_{X,p}(\xi)).
$$
由 (8) 先取 $\eta=0$ 得 $|A|=1$，再得 $A(\xi)A(\eta)=A(\xi+\eta)$。故有实数 $a$ 使 $A(\xi)=e^{\mathrm i a\xi}$。例如在 $\eta=0$ 微分即可。让 $g=k=p$，$\eta=0$，得任意 $f$ 在同一邻域满足
$$
            \widehat q_{Y,f}(\xi)
                  =d^{1/3}e^{\mathrm i a\xi}\widehat q_{X,f}(\xi).
$$
指数尾保证在连通复条带内解析，故等式传至整个实轴，反变换给 $q_{Y,f}(s)=d^{1/3}q_{X,f}(s+a)$。换回磁荷，
$$
              Q_Y(t f)=d^{1/3}e^{-a/3} Q_X(e^a t f).
$$
在零强度比较一次项，$d^{1/3}e^{2a/3}=1$。故 $Q_Y(f)=d^{1/2} Q_X(d^{-1/2} f)$。由 [t13s 全律恢复](../../20261211-tangent-uniqueness/transport/charge.md) 得
$$
                          Y\ \overset{\rm law}=\ d^{-1/2} X .
$$
这完成 (2) 的条件证明。此处取对称三重相关，避免仅用二重相关时无法排除随频率改变的相位。

## 端点和使用边界

$E$ 的等式只需各光滑紧支概率窗，不要求任意大支撑的一致误差。远隔两窗在 (4) 传至实际切线后才放远。即使知道 (1) 本身在正锥上凸，或某一枚窗的值已定标为零，仍需比较 (2) 的形状差。
