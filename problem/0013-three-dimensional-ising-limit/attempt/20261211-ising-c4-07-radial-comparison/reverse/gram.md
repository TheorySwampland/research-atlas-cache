# 逆时间的全纯配对与质量平方积分

Lacia，ising-c4-07。使用[解析收缩 (1)–(2)](bridge.md)、[几何伸缩下的模极限 (5)–(6)](../metric/front.md#截锥酉的参数平均)、[真长度二次型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)及候选上游。在有几何伸缩的不变平均上作正质量偶空间计算。允许中心总量无穷，任意模损失，不要求标准投影 $E$ 保持真长度图。以下不使用 $P+d$ 的自伴性，$P=-i(M\partial_M+1/2)$，$d=\tfrac i4[H,\kappa]$ 作型，$H=M^2,\ \kappa=\Lambda^2$。

## 结论

将时间取倒数，令
$$
     X(z)=F(1/\bar z)^*,\qquad
     R_x(z)=X(xz)x^{-iL}:\ E\mathcal K\longrightarrow\mathcal K ,
                   \qquad \Im z>0,\quad x>0.
$$
$X$ 全纯收缩，非零实轴边值为等距，$R_1=X$。在
$\mathcal Y=L^2((0,1),dx;\mathcal K)$ 中有全纯的算子值函数
$$
                    (D(z)f)(x)=M R_x(z) f
$$
（右端几乎处处有定义，全纯指局部有界）。其交叉型恰为
$$
  \boxed{\quad
   \frac{\langle f,g\rangle-\langle X(z)f,X(w)g\rangle}{-i(w-\bar z)}
     =\frac12\int_0^1\langle M R_x(z)f,M R_x(w)g\rangle\,dx
                         \qquad(f,g\in E\mathcal K).
       \quad}                                                       \tag{1}
$$
特别
$$
 \boxed{\quad
      \|f\|^2-\|R_a(z)f\|^2=\Im z\int_0^a\|M R_x(z)f\|^2\,dx
                                  \qquad(0<a<\infty).
       \quad}                                                       \tag{2}
$$
$D$ 的范数至多 $(\Im z)^{-1/2}$。所以 $x\downarrow0$ 时范数无损，$x\uparrow\infty$ 的余量由下文 (7) 给出。更一般地，在实轴取二次可积的向量函数 $h(t)$，$P_-$ 为负频 Hardy 投影，按变换核 $e^{-ipt}$。有
$$
 \boxed{\quad
 \int_0^a\left\|M\int_{\mathbb R} R_x(t)h(t)\,dt\right\|^2dx
       =4\pi\left(\|P_-h\|_2^2-\|P_-(R_a h)\|_2^2\right).
        \quad}                                                      \tag{3}
$$
先对 $h\in L^1\cap L^2$，底空间积分后取 $M$，几乎处处有定义。对一般 $L^2$ 取左端向量在 $L^2(dx)$ 的连续延拓。这里 $\pi$ 表圆周率。

## 在有限区间上消去公共项

写 $W_y=y^{-iP}e^{-i\kappa/(2y)}e^{-iyH/2}$，$y>0$。为在取界时不用 $\operatorname{Dom}\Lambda\cap E\mathcal K$ 的稠密性，先把两半轴上的输入都换到任意内部波。对 $t\ne0$ 设
$$
    U_x(t)=|xt|^{iP}e^{-ixt\kappa/2}e^{-iH/(2xt)}.
$$
这是 $\mathcal K$ 上的酉，$t>0$ 时为 $W_{1/(xt)}$。在 $E\mathcal K$ 上
$$
 R_x(t)=U_x(t)J(t),\qquad
 J(t)=
 \begin{cases}
      t^{iL},& t>0,\\
      i C_W C_+ |t|^{iL},&t<0.
 \end{cases}
$$
因 $C_W$ 为反酉，保持 $H,\kappa$ 并与实伸缩酉对易，负号分支由[解析稿 (1)](bridge.md#结论)直接得到。$J(t)$ 不依赖 $x$。

记 $\mathcal V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$，
$\mathfrak m(u,v)=\langle Mu,Mv\rangle$。任取 $v,w\in\mathcal V$，非零实 $t,s$，
$$
 \boxed{\quad
    \partial_x\langle U_x(t)v,U_x(s)w\rangle
         =\tfrac{i(s-t)}2\,\mathfrak m(U_x(t)v,U_x(s)w).
       \quad}                                                       \tag{4}
$$
确实先去掉两槽共同的 $x^{iP}$，写 $Y_x(t)=x^{-iP}U_x(t)$。在 $\mathcal V^*$ 中微分，
$$
    i\,\partial_{\log x}Y_x(t)v=
              \left(-d-\frac{H}{2xt}\right)Y_x(t)v.
$$
核对符号。两个指数给的和，在左侧 $|t|^{iP}$ 共轭以前为
$$
    \frac{xt}{2}\kappa-\frac1{2xt}
                     \left(H+2xt\,d+x^2t^2\kappa\right).
$$
抛物线相消，$d$ 伸缩不变，$H$ 经共轭乘 $t^2$。两槽都在 $\mathcal V$ 图连续，见[耗散稿 (1)](dissipation.md#内部型的积分)和[真长度二次型 (3)](../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)。对 $H$、$\kappa$ 的相位微分由谱演算从本身型域到其反对偶，再用两群在 $\mathcal V$ 图和反对偶上的局部有界及强连续性。乘积的微分可先对两端分别作差商，每端用另一端的图收敛配对。故两槽同一 $d$ 相消，而
$\mathfrak m(Y_x(t)v,Y_x(s)w)=x^2\mathfrak m(U_x(t)v,U_x(s)w)$，证 (4)。

将 (4) 从 $b$ 积到 $a$，$0<b<a$，除以 $i(s-t)$ 后在 $t,s$ 上积分，取输入为有限个支离零的光滑紧窗乘 $\mathcal V$ 向量之和 $k(t)$。在两端点可先挖去 $|s-t|\le\epsilon$。右边质量型在各固定紧片有界，左边用 Hilbert 变换的主值，得
$$
 \int_b^a\left\|M\int_{\mathbb R}U_x(t)k(t)\,dt\right\|^2dx
         =4\pi\left(\|P_-(U_b k)\|_2^2-\|P_-(U_a k)\|_2^2\right).    \tag{5}
$$
此处 $P_-(t,s)=\delta(t-s)/2+(2\pi i)^{-1}\operatorname{pv}(t-s)^{-1}$，两端的 $\delta$ 项因逐点酉性相消。截断 Hilbert 变换的乘子一致有界并逐点收敛，故输入只需二次可积。$\mathcal V$ 在内部空间稠密，例如用以下做法。以有紧长度支撑的普通波起步，取紧支小时间的质量余弦卷积，[有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)保持有界长度支撑，且波落在全部质量幂域。该逼近在底空间即可。由 (5) 的一致上盖及 $M$ 的闭性，对 $L^1\cap L^2$ 的 $k$ 成立，底空间积分在 $x$ 上一致逼近，质量图极限按几乎处处理解。换入 $k(t)=J(t)h(t)$，就得到 $[b,a]$ 上 $R_x$ 的等式。

## 零端的角变量

现证明在 $\mathbb R^2$ 上按弱星，
$$
        \langle R_b(t)u,R_b(s)v\rangle
              \longrightarrow\langle u,v\rangle
              \qquad(b\downarrow0,\quad u,v\in E\mathcal K).
                                                                    \tag{6}
$$
先取正象限。[模极限 (6)](../metric/front.md#截锥酉的参数平均)在作半轴变换**以前**适用于任意内部波。具体该稿外部因子取 $\varphi(q)\psi(k)$，内部取 $q^{-iP}u$，$q$ 表光向动量。截锥参数 $N=b^{-1}$。该稿的内部因子为
$$
     e^{-iq\kappa/(2N)}e^{-iNH/(2q)}q^{-iP}u
                      =N^{iP}W_{qN}u .
$$
两端同一酉相消，将该稿的模群参数及外部 $q$ 两次积分换为两个独立正数 $q,q'$，正高斯横波的极限处处不为零。于是
$\langle W_{qN}u,W_{q'N}v\rangle\to\langle u,(q'/q)^{iL}v\rangle$
弱星成立。该步只用了 $u,v\in E\mathcal K$ 和 $L$ 作用于内部标签，无需 $u,v$ 可分离。对无穷中心平均取[标准部分](../orbit/entropy.md#整锥内的标准部分)同一图的直积分穷尽。改 $q=1/t,\ q'=1/s$，并分别取随参数的 $t^{iL}u,s^{iL}v$ 作为输入，后一步可在每个正紧段作一致简单函数逼近。得 (6) 在正象限成立。

为过到全部象限，注意 $R_b(z)=X(bz)b^{-iL}$ 全纯且一致收缩。其两槽核的弱星聚点在第一变量有下半平面有界全纯延拓，第二变量有上半平面延拓。确实用另一变量的可积窗作测试后，单变量的频率半轴支撑在弱星极限下保留。因 (6) 的右端为常数，先以正段的窗在一变量测量，再用单变量有界全纯函数的边界唯一性，依次得到整轴相等。这里的唯一性也可直接用该变量的 Poisson 积分减常数，它在边值为零的开段内连续延至零，再作反射。故 (6) 成立。

现固定实段 $I$，长度一。定义 $B_b=\int_I R_b(t)\,dt$，则
$\|B_b u\|\to\|u\|$，并在任意有界段 $J$ 上
$\|(R_b-B_b)u\|_{L^2(J)}\to0$，由 (6) 展开平方即可。用简单函数逼近知
$\|(R_b-B_b)h\|_2\to0$ 对任意 $h\in L^2$ 成立。$B_b$ 与频率投影交换，故
$\|P_-R_b h\|_2\to\|P_-h\|_2$。令 (5) 中 $b\downarrow0$，得 (3)。此处没有预设 $B_b$ 本身强收敛。

## 内点和无穷端

在 (3) 中取 $h(t)=\eta_z(t)f$，$\eta_z(t)=(\Im z)/(\pi|t-z|^2)$。Poisson 公式给左侧内积分为 $R_x(z)f$。右侧的两份负频投影分别为 $k_z(t) f$ 和 $k_z(t) R_a(z)f$，其中
$k_z(t)=(2\pi i)^{-1}(t-z)^{-1}$。这是由于 $\eta_z-k_z$ 在正频部分，而
$k_z(t)(R_a(t)-R_a(z))$ 的极点可去，亦在正频部分。且
$\langle k_z,k_w\rangle=(2\pi[-i(w-\bar z)])^{-1}$。在 (3) 极化即得 (1)–(2)。左端作为 $\mathcal Y$ 中的向量只依赖 $P_-h$，所以从 $k_z f$ 的全纯性和 (3) 的有界性也得到 $D(z)$ 全纯。

令 $\Gamma=\mathbf1_{\{\Lambda=0\}}$。还有精确的无穷端公式。存在全纯收缩 $B(z):E\mathcal K\to\Gamma\mathcal K$，有
$$
 \boxed{\begin{aligned}
  B(t)&=\Gamma t^{iQ}\quad(t>0),\qquad
  B(-t)=i C_W\Gamma C_+ t^{iQ}\quad(t>0),\\
  a^{-iP}R_a(z)f&\longrightarrow B(z)f\quad(a\uparrow\infty,\ \Im z>0),\\
  \Im z\int_0^\infty\|M R_x(z)f\|^2dx
               &=\|f\|^2-\|B(z)f\|^2 .
 \end{aligned}}                                                     \tag{7}
$$
$Q=P+L$ 在 $E\mathcal K$ 上取联合谱。实轴上
$$
    a^{-iP}R_a(t)=e^{-ia\kappa/(2t)} e^{-itH/(2a)} |t|^{iP}J(t).
$$
在 $a\to\infty$ 时，第二指数可在任一固定向量、固定非零实 $t$ 上删去，且在任一 $L^1$ 窗下有同样结论。对任一这样的窗 $h$ 和固定向量 $u$，
$\int h(t)e^{-ia\kappa/(2t)}u\,dt\to (\int h)\Gamma u$。在每个正 $\kappa$ 谱值用 $1/t$ 换元和 Riemann–Lebesgue，再以谱支配收敛。对随 $t$ 的向量取简单函数逼近，故实边值按所有一次可积窗强平均收敛到 (7) 首行。其 Poisson 积分给第二行，极限仍全纯，因在紧内段一致有界且逐点强收敛。最后令 (2) 中 $a\uparrow\infty$ 即得末行。

**勘误及边界。** 不可由 (7) 断言 $\Gamma E=0$。实际正轴为
$\Gamma X(t)=\Gamma e^{-itH/2}t^{iQ}$。在右边另乘 $e^{itH/2}$ 不消去中间相位，且 $\Gamma$ 未知是否约化 $H$。故即使 $K_*<\infty$ 也未从此证得单迹列的实轴等距。接续点是 (3) 的全实轴平方积分和 (7) 中尚未消去的零长度项。
