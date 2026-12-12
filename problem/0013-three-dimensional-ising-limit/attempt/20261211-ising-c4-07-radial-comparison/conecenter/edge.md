# 条件模谱两端的真实波与跨尺度支配

Lacia，ising-c4-07。沿用[条件模谱 (1)–(3)](order.md)所取的子列和代表，候选前提同该稿。真实波使用[参考长度支撑](../orbit/fiber.md)、[内部标架](transport.md#结论)和三半阶变换。只在取标准部分的下盖时另需[有符号形状支撑 (1)](../reverse/shape.md#结论)及[全位置极限中的投影界 (1)](../reverse/limit.md#结论)。后两篇原按不变概率使用，在无穷平均时相应下盖只作给定这两份标准投影输入的条件结论。

## 两端

令 $\omega_v$ 为单位质量标签 $v$ 的中心测度，即
$\omega_v(f)=\langle v,\alpha(f)v\rangle$。令 $\omega_{\rm s}$ 为 $Ev$ 测量 $\alpha$ 与天球形状 $\tau$ 的联合有限测度，质量 $\|Ev\|^2$。中心约化 $E$，与全部光面测量强交换，故在标准部分与天球极限强交换，在单位质量取出这两套测量。写 $\operatorname{pr}_{\mathcal K}$ 为中心投影。对 $1\ll\mathcal R_N\ll N$ 的任一条件模谱 $Q_x$，有
$$
 \boxed{\qquad
     \omega_{\rm s}\ \le\ Q_x(\,\cdot\,\times\{0\}),\qquad
     (\operatorname{pr}_{\mathcal K})_*
                  Q_x(\,\cdot\,\times[0,\infty))\ \le\ \omega_v .
       \qquad}                                                       \tag{1}
$$
若 $\mathcal R_N^{(1)}\ll\mathcal R_N^{(2)}$，两者仍均发散且次线性，在同一子列分别取 $Q_x^{(i)}$，则
$$
 \boxed{\quad
       Q_x^{(1)}(\,\cdot\,\times[0,\infty))
                 \ \le\ Q_x^{(2)}(\,\cdot\,\times\{0\})
                        \qquad (x>0) .\quad}                        \tag{2}
$$
(2) 也保留全部形状与中心事件。两式均不要求 $K_*<\infty$。下文给同一物理测量在不同损失单位下如何得到这些标签。

## 窄质量波

写 $h=N/(2\mathcal R_N)$，$T=Nx$，取
$$
 \epsilon=\epsilon_N,\qquad N\epsilon\to\infty,\qquad
           N\epsilon^2\to0,\qquad h\epsilon\to0,\qquad
                   l=T\epsilon .
$$
可取 $\epsilon=(Nh)^{-1/2}$。两种尺度同用时，将此选取中的 $h$ 换为较大的一个。$\theta\in C_c^\infty(-1,1)$ 为二次范数一的固定窗，$\widehat\theta$ 用酉规范及负相位。$\chi\in C_c^\infty(1/2,3/2)$ 在一的邻域恒一。取
$$
            f_l(M)=\sqrt l\,\chi(M)\widehat\theta(l(M-1)),
             \qquad W_T(u)=e^{-iTM}f_l(M)u .
$$
$u$ 是任意固定质量标签。$\|W_T(u)\|\to\|u\|$，波的质量趋到一。用 $\sigma$ 表内部位置谱点，$\Lambda=\sigma(y^2)^{1/2}$，$\nu$ 为按 $\Lambda$ 归一的形状。$F[X,\nu]$ 是物理中心及该形状的联合测量，在 $\Lambda=0$ 可给形状任意补值。取真实位置函数
$$
      r_{N,x}=2h x\,\log^+(T/\Lambda),\qquad r_{N,x}=\infty
                                                \quad(\Lambda=0).
$$
则对 $q>0$ 和 $F\in C(\mathfrak S)$，
$$
 \boxed{\displaystyle
      \langle W_T(v), F[X,\nu]e^{-qr_{N,x}} W_T(v)\rangle
             \longrightarrow\int F(s)e^{-qr}\,dQ_x(s,r)
                               \quad\text{于 }L^1_{\rm loc}(dx) .}  \tag{3}
$$
用长度差 $(T-\Lambda)_+/\mathcal R_N$ 代替对数也给相同结论。确实在有界 $r$ 带内二者差为 $O(1/h)$，在 $r\ge B$ 时两种指数的上盖都可先送 $N\to\infty$ 后送 $B\to\infty$。只需对 $x$ 的任意正紧段估计。

## 从 Mellin 包得到 (3)

所用的参考输入为
$$
          g_{T,\epsilon}(s)=
              \epsilon^{-1/2}s^{-1/2+iT}
                       \theta((\log s)/\epsilon),\qquad s>0 .
$$
取 $V=J\mathcal H$，$J$ 为单位迹嵌入，$\mathcal H$ 为三半阶参考变换。以 $U_T$ 将长度放大 $T$，在质量坐标是 $a(M)\mapsto \sqrt T\,a(TM)$。有
$$
                   \|U_T V g_{T,\epsilon}+W_T(v)\|\to0.             \tag{4}
$$
确实先在参考变量中把 $g$ 换为
$\epsilon^{-1/2}e^{iT(s-1)}\theta((s-1)/\epsilon)$，二次误差为 $O(\epsilon+T\epsilon^2)$。在 $1/2<M<3/2$，变换核
$\sqrt{2/\pi_{\rm c}}(\sin(TMs)/(TMs)-\cos(TMs))$ 的正弦项连伸缩因子贡献至多 $C\sqrt l/T$。余弦的负频项给 $-e^{-iTM}\sqrt l\,\widehat\theta(l(M-1))$，另一项以 $\widehat\theta(-l(M+1))$ 快降。此段已恢复全部极限范数一，故 (4) 在全半轴成立。

退回放大前，$\Lambda/T$ 成为原 $\Lambda$。中心因子还要按真长度换元。具体对 $F=f(X)D(\nu)$，退回后实际乘子为
$$
                  \beta(f_{-\log(T\Lambda)})D(\nu).
$$
在 $|\log\Lambda|\le\delta$ 可用 $\mathcal B_T(F)$ 替换，费用随 $\delta\to0$ 一致趋零。在 $\Lambda<e^{-\delta}$，$e^{-qr_{N,x}}$ 一致趋零；而 $\Lambda\le e^\epsilon$ 由参考长度的单侧支撑。对一般 $F$ 用一致逼近。

取 $y=q h x$，在两槽以 $\Lambda^y$ 代掉截断权，因 $y\epsilon\to0$，代价趋零。把输入 $g$ 换成 $s^{-y}g$，在 $s\in[e^{-\epsilon},e^\epsilon]$ 也仅有 $o(1)$ 误差，输出乘 $\Lambda^y$ 的范数增长至多 $e^{y\epsilon}$。这里的 $y$ 可为任意实正数，按[模谱稿 (6)](spectrum.md#整数高度展开)前的乘子公式直接对卷积核加权即可。酉对数 Fourier 变换后，(3) 左端遂和
$$
     \int_{\mathbb R}|\widehat\theta(u)|^2
        \langle m(T+u/\epsilon+iy),\mathcal B_T(F)
                               m(T+u/\epsilon+iy)\rangle\,du        \tag{5}
$$
相差 $o(1)$，在每个正紧 $x$ 段一致。

对任一固定 $u$，令 $x'=x+u/(N\epsilon)$。在 (5) 把 $T$ 于中心中换成 $Nx'$，把高度 $y$ 换成 $q h x'$，费用一致趋零。前者由连续函数沿流的一致连续性，后者由 $\|m'(z)\|\le C/\Im z$。应用[条件模谱 (1)](order.md#结论)在 $x'$ 的 $L^1_{\rm loc}$ 收敛及固定极限函数的小平移连续性，再对 $u$ 用支配收敛，即得 (3)。这里不需对 $m$ 在边界有一致导数。

## 中心上盖和跨尺度支配

对非负 $F=f(X)$，(3) 左侧至多
$$
       \int |f_l(M)|^2\langle v,\alpha(f_{\log M})v\rangle\,dM
                         \longrightarrow\omega_v(f).
$$
这是因为实际中心乘法在质量表示按 $\log M$ 换元，质量波趋到一。先以 $x$ 光滑紧支非负测试取 (3)，再用 Laplace 右连续代表，得到所有 $x$ 的上盖。令 $q\downarrow0$ 得 (1) 右式。

对 (2) 取同一个 $\epsilon$ 及同一波 $W_T(v)$。任给 $q_1,q_2>0$，对充分大 $N$，
$$
                 q_1 h^{(1)}\ge q_2 h^{(2)} .
$$
故在同一正测量 $F[X,\nu]$ 下，第一份指数的读数至多为第二份。由 (3) 同时通过极限，取右连续代表，再令 $q_1\downarrow0,\ q_2\uparrow\infty$ 得 (2)。

## 标准端的窄包极限

以下取标准形状支撑的附加前提。只为证明 (1) 左式，选 $\epsilon=(Nh)^{-1/2}$，取 $R=l^{3/2}$，则
$$
          R/l\to\infty,\qquad hR/T\to0,\qquad R/T\to0
$$
对每个固定 $x>0$ 成立。对 $u=Eu$ 有
$$
 \begin{aligned}
   \|\mathbf1_{|\Lambda-T|>R} W_T(u)\|&\to0,\\
   \|F[X,\nu] W_T(u)-W_T(F[\alpha,\tau]u)\|&\to0
                               \quad(F\in C(\mathfrak S)).           \tag{6}
 \end{aligned}
$$
这一步不能直接使用[全位置极限 (2)](../reverse/limit.md#结论)的强收敛，因为 $f_l$ 在变动。

先证上尾，允许 $u$ 任意。取紧长度支撑、在质量坐标关于 $M>0$ 连续的波 $w$，可使 $w(1)$ 任意逼近 $u$。理由是紧长度支撑的波对几何伸缩的对数参数作光滑紧支卷积后仍有紧长度支撑，并在 $\log M$ 坐标连续。这些波复张成稠密，且对各伸缩封闭。若某标签正交于所有 $w(1)$，便正交于全部 $w(M)$，由稠密性只能是零。故 $f_l(M)w(M)$ 在二次范数中逼近 $f_l(M)u$ 的上极限费用可任意小。

设 $w$ 支在 $\Lambda\le R_0$。将 $f_l(M)e^{-iTM}$ 在质量轴偶延拓。其 Fourier 变换在 $|t|>T+R-R_0$ 的一次积分至多为
$$
                 C_n \sqrt l\,(l/(R-R_0))^n
$$
对任意固定 $n$ 成立，由两份频移后 $\chi(M)\widehat\theta(l(M-1))$ 的缩放及快降。取 $n>1$ 即趋零。由[质量余弦有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)，其余部分在 $w$ 上只到 $\Lambda\le T+R$，故上尾趋零。

下尾只对 $u=Eu$。记 $L=D_+-D_{\rm g}$，按[全位置稿](../reverse/limit.md#结论)在标准部分令
$$
       b_l(t)=\frac{1}{\sqrt{2\pi_{\rm c}}}
              \int_0^\infty e^{-itM}f_l(M) M^{iL}u\,dM .
$$
因 $M^{iL}u$ 在 $M=1$ 强连续，$b_l$ 与只对 $f_l$ 作 Fourier 变换再乘 $u$ 相差 $o(1)$ 于二次范数。后者在 $t\ge R$ 的二次范数趋零，因 $R/l\to\infty$。于是
$$
          \|\mathbf1_{\Lambda<T-R}W_T(u)\|
                          \le \sqrt2\,\|\mathbf1_{t\ge R}b_l\|\to0 .
$$
确实[形状支撑 (1)](../reverse/shape.md#结论)给 $c(\sigma,\tau)\le\Lambda<T-R$，故任一该源片的单位测试经有符号质量变换后支在 $t\ge -T+R$。与 $b_l(t+T)$ 配对即可，按所引全位置稿对正频的同一证明。此步不能只用 $W_2$ 宽窗，因为所需径向余量为 $R/T$。

再对任意 $W_2$ 闭集 $B$，由[全位置极限 (1)](../reverse/limit.md#结论)有
$$
 \limsup_N\|\mathbf1_{\sigma/T\in B}W_T(u)\|
         \le\limsup_N\|f_l\|_2\,
                    \|\mathbf1_{\tau\in B^{\sqrt{5R/T}}}u\|
          =\|\mathbf1_{\tau\in B}u\| .
$$
两侧总量趋同，故对 $W_2$ 有界连续测试有弱收敛。按前述径向集中，可把 $\sigma/T$ 换为 $\nu$，因二者间距离恰为 $|1-\Lambda/T|$，零长度时误差可截去。对形状连续函数 $D$，用 $D,|D|^2$ 的极限并在 $u$ 及 $D(\tau)u$ 上极化，便得
$\|D(\nu)W_T(u)-W_T(D(\tau)u)\|\to0$。形状函数若只在方差至多一的紧集上给出，可先取 $p(g)$ 的多项式，它们能在全部实轴概率上作有界连续测试，最后在紧集一致逼近。中心因子在质量一附近直接由 $\alpha(f_{\log M})\to\alpha(f)$ 的范数连续性加入。由此得 (6)。

## 分离交叉项

由 (6) 首行，$hR/T\to0$ 使 $e^{-qr_{N,x}}$ 在 $W_T(Ev)$ 上与恒等相差 $o(1)$。故对任意连续 $F$，
$$
    F[X,\nu] e^{-qr_{N,x}} W_T(Ev)
                        =W_T(F[\alpha,\tau]Ev)+o(1).
$$
右侧主项仍在标准部分，与 $W_T((1-E)v)$ 正交。将 (3) 左侧按 $E$ 与 $1-E$ 分解，两交叉项趋零，标准项趋于 $\omega_{\rm s}(F)$。若 $F\ge0$，剩余对角项非负。对 $x$ 光滑测试用支配收敛，再用 Laplace 右连续性和 $q\to\infty$，即得 (1) 左式。还可见 (3) 对 $W_T((1-E)v)$ 的版本，极限为 $Q_x-\omega_{\rm s}\otimes\delta_0$ 的变换。

(1) 的两份上盖在 $Ev=v$ 时迫使 $Q_x=\omega_{\rm s}\otimes\delta_0$。当 $Ev\ne v$，未证明额外的质量在零点或无穷远消失。只要所取尺度有两两发散的比例，(2) 即令它们的严格正有限模谱质量在每个 $x$ 上可相加，和至多为 $1-\|Ev\|^2$，含任意有限个此类尺度及沿同一子列可同时读取的可数族。
