# 固定剪切对低质量磁波的强消失

Lacia，ising-c2-08。三维最近邻、单位耦合、精确临界、零场、无限自由态的任意实际切线 $X$，$K_X(1)=1$。采用[实时间应力 (1)](../operator.md)、02 [逐条光线剖面 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/ward.md)、[位置的强连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)、[单磁谱界及换元](../../20261211-ising-c4-02-entropy/front/coefficient.md)、06 [位置零集 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/atom.md)、t16w [无零长度](../../20261211-conformal-locality/midpoint/exclude.md)及各自候选前提。整光线上使用[角平均](../ward/causal.md#从局域通量到全光线)、07 [任意输出](../../20261211-ising-c4-07-radial-comparison/global/angle.md#逐侧式)的能量图稠密步骤。此处需要同一输入在含磁列的奇扇区，逐切线的接口同 02 [同向光线](../../20261211-ising-c4-02-entropy/front/magnetic.md)。未假定切线自身有尺度律，也未用极点系数已经可测或非零。

## 结论

写 $D$ 为时间能量，$M$ 为全输出质量，$\eta$ 为 Minkowski 度规。用以下局域剪切及其真空列
$$
 \Theta=\eta^{\alpha\beta}T_{\alpha\beta},\qquad
 \mathcal T_{\alpha\beta}
   =\square T_{\alpha\beta}
     -\tfrac12(\eta_{\alpha\beta}\square-\partial_\alpha\partial_\beta)\Theta .
$$
$\mathcal T$ 守恒且无迹。记 $m$ 为单磁输入质量，$J$ 为该标量嵌入。单磁范数的外部测度是 $d^2\mathbf p/E_m$，其中 $E_m=\sqrt{|\mathbf p|^2+m^2}$，内部测度是 $d\rho_X(m)$。令
$$
     h_X(t)^2=K_X(1/t)/t,\qquad
     u_{t,X}=J\left[\frac{f(\mathbf p,m/t)}{h_X(t)}\right],
              \qquad 0<t\le1 .
$$
先取 $f$ 在 $(\mathbf p,r)\in(\mathbb R^2\setminus\{0\})\times[0,\infty)$ 上连续紧支。也允许在每个所需的固定能量图内一致可逼近的族，即给定任意精度后，所有充分小 $t$ 上可取同一个 $f$ 作近似，或从固定有限表中选择。以下极限可对实际切线一致。

对任意 Schwartz 张量窗 $\varphi$，
$$
 \boxed{\begin{aligned}
   \|(1+D)^j\mathcal T(\varphi)u_{t,X}\|&\longrightarrow0
       &&\big(\operatorname{supp}\widehat\varphi\Subset\{K^2<0\},\ t\downarrow0\big),\\
   \|(1+D)^j\mathbf1_{M\le l}\,(\square\mathcal T)(\varphi)u_{t,X}\|
       &\longrightarrow0 &&(l,t\downarrow0).
 \end{aligned}}                                                        \tag{1}
$$
$j$ 可取任意非负整数。第一行的剪切窗限制在动量侧，第二行可以用真局域窗。$l,t$ 在第二行独立趋零。两行都是完整奇空间的普通向量估计。

## 位置窗

记 $A_q=\mu(e^{iqx})$，$x$ 是内部中心位置。给定 $g\in C_0(\mathbb R)$ 及连续紧支的 $F(r)$，
$$
       \left\|\mu(g)\,J[F(m/t)]/h_X(t)\right\|\longrightarrow0 .       \tag{2}
$$
事实上换到 $X^{[t]}=\sigma_{-\log t}X$，右槽变成 $J_{X^{[t]}}F(m)$，剖面变成 $g(x/t)$。按交换概率的 Cauchy 不等式，平方由 $|g(x/t)|^2$ 的读数控制。对任一 $a>0$，用 $\|g\|_\infty^2$ 乘支在 $[-2a,2a]$、在 $[-a,a]$ 为一的光滑窗，再加 $\sup_{|x|\ge a}|g(x/t)|^2$ 上盖。固定窗的读数随切线连续。可张量上一枚共同的外部正紧 $b,k$ 窗，先以 $m^2$ 的光滑函数一致逼近 $F$，由单磁共同谱上盖和位置强连续性即得。紧性取列极限，再送 $a\downarrow0$，用 $\mu(\{0\})=0$。这里实际只需该零原子在磁腿上消失。有限网逼近还给 $F,g$ 在固定支撑连续函数和 $C_0$ 的紧族内的一致版本。

## 两条零轴复原剪切

取 $n=(1,\cos\theta,\sin\theta)/\sqrt2$，$\bar n=(1,-\cos\theta,-\sin\theta)/\sqrt2$，$e=(0,-\sin\theta,\cos\theta)$。在紧类空片写
$$
             K=\lambda n+qe,\qquad q\ne0 .
$$
每个 $K$ 有两种表示。确实 $K\cdot n=0$ 有两个单根，角导数的模为 $|q|/\sqrt2$。若 $P$ 为 $K^\perp$ 上的对称无迹张量，则对这两条零轴的 $P_{nn}$ 就是全部资料，因为在零基下混合项为零。特别是 $\widehat{\mathcal T}_{nn}=-K^2\widehat T_{nn}$。用小片分割、坐标 Jacobian 与这两条复原式，$\mathcal T(\varphi)$ 可写为有限个
$$
             \int d\theta\,d\lambda\,dq\
                w(\theta,\lambda,q)\widehat T_{nn}(\lambda n+qe)       \tag{3}
$$
之和，$w$ 光滑紧支且 $|q|$ 有正下限。固定 Fourier 常数可收进 $w$。这里对 $\theta$ 的积分先在测试上作，因而 (3) 是普通应力窗。

沿每条零轴用 $p=a n+b\bar n+k e$，$2ab=M^2+k^2$。将 $w$ 对 $\lambda$ 作 Fourier 积分，写其系数为 $w_s(\theta,q)$。由整光线剖面等式，(3) 在外动量紧片上的作用可以读成对 $\theta,s$ 积分的以下向量，忽略一个固定规范常数，
$$
          b\, e^{isa}\int w_s(\theta,q) A_q
                \big(e^{-isa}u_{t,X}\big)(b,k-q)\,dq .               \tag{4}
$$
符号约定为 $K=p_{\rm out}-p_{\rm in}$，反号约定只将权作反射。具体地，$u=0$ 平面完整光线在横向频率 $q$ 给 $b e^{iqY} A_q$，平移到 $u=s$ 在左右乘 $e^{isa},e^{-isa}$。先在 $s,\theta$ 上积分，角平均后的应力测试恰为 (3)，故不使用裸单光线的任意点值。由 $b$ 的型上盖和 $w_s$ 的迅降可撤去平移截断。两侧普通能量光滑测试足够确定全部输出，$b=0$ 的项在整光线处为零。内外两槽读作不同的质量变量，不能把 (4) 中的两个法向平移先消掉。

对紧支 $f$ 可以把两端都限在固定普通能量带 $D\le E_0$。输出如此取是由 (3) 的传递支撑，$E_0$ 可增大。又可在 (4) 中切到 $b\ge c>0$，因为任一端在该带内都有 $|k|\le(2\sqrt2 E_0 b)^{1/2}$，而两端横频差 $q$ 离零。故在 $s$ 的固定有界段、$b,k$ 的这些紧片上，(4) 的输入磁函数在 $r=m/t$ 坐标连续紧支且随 $b,k,q,\theta,s,t$ 连续直到 $t=0$。这用的是标量行，外坐标从 $(b,k)$ 回到 $\mathbf p$ 时只用到 $m^2$。先将 $s$ 大端用 $w_s$ 迅降一致删去。剩下的输入函数乘 $w_s$ 在 $q,r$ 的固定紧盒上可一致逼近为有限项 $g_0(q)F(r)$，系数随外参有界，$g_0$ 光滑紧支。误差由 $\rho_X([0,Ct])\le C' h_X(t)^2$ 和 $A_q$ 的收缩性支付。每一项对 $q$ 积分后正是 (2)，$g(x)=\int e^{iqx}g_0(q)dq$。最后的 $e^{isa}$ 是酉，外端能量截断为收缩，$db\,dk/b$ 在保留片上有限。对 $\theta,s$ 积分证明 (1) 首行。

## 任意传递的低输出

证明 (1) 次行。仍先用紧支 $f$。由实时间图上盖可把输出限在固定大能量带，在输入和输出上也可插入任意平移谱截断，误差估计在应力作用之前或之后作。取 $P,P'$ 为这两带内的输出、输入小片投影。分布乘以 $(p-p')^2$ 等价于
$$
   -P(\square\mathcal T)(\varphi)P'
     = PM^2\mathcal T(\varphi)P'
       +P\mathcal T(\varphi)M^2P'
       -2P p^\alpha\mathcal T(\varphi)p_\alpha P'.                  \tag{5}
$$
右边是两端分开的有限和。若输出能量至多 $\epsilon$，范数为 $O(\epsilon+t^2)$，因为输入质量至多 $Ct$。剩下的两端能量均有正下限，质量分别至多 $l,Ct$。以空间动量方向作等宽 $\epsilon$ 分割。角区间距离至多两格时，在 (5) 中用同一个未来零单位时间向量 $n_0$，两端分别写 $p=D n_0+O_\epsilon(l^2)+O(\epsilon)$、$p'=D'n_0+O(t^2)+O(\epsilon)$。主项因 $n_0^2=0$ 正好消去。由每行每列邻块数有界，所有邻块的算子和仍是 $O(\epsilon)+O_\epsilon(l^2+t^2)$。其中 $O(\epsilon)$ 的常数可在固定上能带内一致取，低能下限只用于质量误差。

其余块在固定 $\epsilon$ 时只有有限个。取 $l,t$ 足够小，它们的传递在紧类空片内，可用固定光滑截断将 $\widehat\varphi$ 限在该域。锐角分割后的输入仍可用连续方向窗在能量图中一致逼近，因为输入有固定径向紧片，质量归一后角变量的体积界一致。故每一块用 (1) 首行趋零。先送 $l,t$，再送 $\epsilon$，最后用输出高能图尾。一般 $u_{t,X}$ 由图逼近得到结论。

此法只给固定测试的强收敛。特别没有得到 $o(h_X(t))$ 的归一余量，也没有将剪切改为迹本身。下页的[两枚出射壳](shell.md)给真实双磁测试。
