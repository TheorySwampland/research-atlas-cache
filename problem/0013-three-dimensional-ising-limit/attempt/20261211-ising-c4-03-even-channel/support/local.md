# 任一正质量小窗的严格压力下界

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[法向导数 (1)–(4)](current.md)、[联合谱条带 (1)–(5)](rapidity.md)及其候选输入。题面为[三维临界最近邻 Ising 的 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。只用增广网的单磁压力、磁质量和整锥标准部分。**不假设**整锥真空分离、整枚高斯压力有限、质量谱有密度或存在任何尺度平均。所需上界仍待证。

## 判据

固定任意单位距离二点为一的实际切线 $X$，任意实 $g\in C_c^\infty(0,\infty)$ 且 $g\not\equiv0$。不预先要求 $g$ 有正磁质量。写 $\chi(x)=g(e^x)^2$，$d\lambda_X(x)$ 为 $d\rho_X(m)$ 按 $x=\log m$ 的推前。取

$$
 \begin{gathered}
   2\delta_+-1<\gamma<1+2\delta_- ,
                 \quad j(t)=\frac{\cosh t}{\pi\sinh^2 t},\\
   L_\gamma^*\chi(x)=\operatorname{pv}\int_{\mathbb R}
       j(t)\big(\chi(x)-e^{-\gamma t}\chi(x-t)\big)\,dt .
 \end{gathered}
$$

$\delta_\pm$ 如[质量累计量 (2)](outer.md#质量累计量)。每个候选磁维数 $d\in[\alpha,\beta]$ 都允许取 $\gamma=2d-1$。压力核 $H_X$ 和高频读数 $\ell_X[g]$ 用[法向导数稿 (3)](current.md#任意单磁窗)的约定。则

$$
 \boxed{\displaystyle
  2\ell_X[g]=16\pi^2\lim_{\epsilon\downarrow0}
       H_X\!\left[\frac{\epsilon\,g(m)g(n)}
                       {\epsilon^2+(m^2-n^2)^2}\right]
                   \ \ge\ \int L_\gamma^*\chi(x)\,d\lambda_X(x).}   \tag{1}
$$

右边有限，左边可以为正无穷。若对一组 $g,\gamma$ 有等号，则 **$X$ 的整场以 $d=(1+\gamma)/2$ 伸缩协变**。若 $X$ 非固定，任取一枚上述正质量小窗及任意上述 $\gamma$，压力都严格超过这个可由二点计算的数。因此，若每枚实际切线均有一组达到下界的参数，按 07 [排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选输入即得完整 C。允许在事先指定的任一非空开质量带内选取 $g$。

## 三种代价

只有 $\ell_X[g]<\infty$ 且 $\int\chi\,d\lambda_X>0$ 时须使用标准部分。此时记 $w(x)dx$ 为[法向导数稿 (4)](current.md#任意单磁窗)的标准部分磁质量，$d\lambda_\perp=d\lambda_X-w(x)dx$。由该稿 $w>0$ 几乎处处，$\chi\lambda_\perp=0$。置非负函数

$$
 \begin{aligned}
     h(a,b)&=a\log(a/b)-a+b,\\
     e_\gamma(x)&=\int_{\mathbb R}j(t)\,
                h\big(w(x),e^{-\gamma t}w(x+t)\big)\,dt .
 \end{aligned}
$$

固定 $0<\theta_0<\pi/2$。用[联合谱稿 (3)](rapidity.md#一层损失的向下传递)的损失 $d_{\theta_0}$，实测试按本端[标准部分](current.md#磁质量的标准部分)取。外部实窗 $A\in C_c^\infty((0,\infty)\times\mathbb R)$，按 $db\,dk/b$ 归一，$\eta=(u,v)$，$d\eta=du\,dv/u$。令

$$
  b_A(x)=w(x)\int |A(e^x u,e^x v)|^2 e^x
        \int_{\mathbb R}
       \frac{\pi\, d_{\theta_0}(x+t,\eta)}
               {2\theta_0^2(\cosh(\pi t/\theta_0)+1)}
                                         dt\,d\eta .
$$

则有

$$
 \boxed{\displaystyle
  2\ell_X[g]-\int L_\gamma^*\chi\,d\lambda_X
    \ \ge\
    -\int L_\gamma^*\chi\,d\lambda_\perp
              +\int\chi e_\gamma\,dx+\int\chi b_A\,dx .}             \tag{2}
$$

右侧三项分别非负。第一项检测未进入标准部分的磁谱，第二项检测实际标准部分密度是否为指定幂，第三项来自整个联合谱条带的损失。每一枚 $A$ 各自给出 (2)，不能把多个 $A$ 的末项直接相加。

## 倾斜后的算术平均

先核实测试与极限。$L_\gamma^*\chi$ 的积分在零点取正负配对，因二阶差有界而收敛。在 $\chi$ 的支撑外取充分大的 $|x|$，有 $|L_\gamma^*\chi(x)|\le C e^{-|x|-\gamma x}$。质量上盖给

$$
         \lambda_X([n,n+1])
            \le C(e^{2\delta_- n}+e^{2\delta_+ n})
                         \qquad(n\in\mathbb Z).
$$

故正负两尾均可积。每个 $\chi(x)=0$ 之点都有 $L_\gamma^*\chi(x)<0$，因为 $\chi$ 非负、非零，且该点的一阶导数为零。于是 $\lambda_\perp$ 项非负，若 $\lambda_\perp\ne0$ 就严格正。若 $\int\chi\,d\lambda_X=0$，左边压力本身为零，右边二点积分严格负，(1) 已证且无等号。若 $\ell_X[g]=+\infty$ 结论亦直接成立。

余下取标准部分。令 $P_\theta$ 为[外函数稿](outer.md)的偶概率密度。对数质量上设

$$
     W_\theta(x)=\int P_\theta(t)e^{-\gamma t}w(x+t)\,dt,\qquad
     V_\theta(x)=\exp((P_\theta*\log w)(x)).
$$

由 (1) 的 $\gamma$ 范围和质量上盖，$W_\theta$ 局部可积且固定 $\theta>0$ 时几乎处处有限。$\log w$ 可积于 $e^{-|x|}dx$。$P_\theta$ 一阶矩为零，所以 $V_\theta$ 也是倾斜量 $e^{-\gamma t}w(x+t)$ 的几何平均。故

$$
    W_\theta(x)-V_\theta(x)
       =\int P_\theta(t)h\big(V_\theta(x),e^{-\gamma t}w(x+t)\big)dt
                    \ \ge0 .
$$

按 Poisson 近似单位，$V_\theta\to w$ 几乎处处。由 $P_\theta(t)/\theta\to j(t)$ 及 Fatou 得

$$
    \liminf_{\theta\downarrow0}
       \int\chi(x)\frac{W_\theta(x)-V_\theta(x)}{\theta}dx
                          \ge\int\chi e_\gamma\,dx .                \tag{3}
$$

另外直接换序并按 $x$ 平移，

$$
    \lim_{\theta\downarrow0}
        \int\chi(x)\frac{w(x)-W_\theta(x)}{\theta}dx
                         =\int w(x)L_\gamma^*\chi(x)\,dx.           \tag{4}
$$

确实将平移和倾斜放到 $\chi$ 上后，$|t|<1$ 用两向二阶差，$|t|\ge1$ 用 $P_\theta(t)/\theta\le C e^{-|t|}$。上面的指数尾与质量上盖对两处均保证绝对支配。

## 条带损失和等号

在[法向导数 (2)](current.md#磁质量的标准部分)取 $\phi(x,\eta)=A(e^x u,e^x v)g(e^x)$。把 $w-V_\theta e^{-d_\theta}$ 拆为 $w-W_\theta$、$W_\theta-V_\theta$ 和 $V_\theta(1-e^{-d_\theta})$。前两项对 $\eta$ 积分后直接给 (4)、(3)，因 $\int e^x|A(e^x u,e^x v)|^2 d\eta=1$。第三项使用[联合谱子带 (3)](rapidity.md#一层损失的向下传递)。对任何趋零序列，取共同满测集，

$$
  \liminf \frac{1-e^{-d_\theta(x,\eta)}}{\theta}
       \ge \int_{\mathbb R}
          \frac{\pi\,d_{\theta_0}(x+t,\eta)}
                      {2\theta_0^2(\cosh(\pi t/\theta_0)+1)}\,dt .
$$

因为 $V_\theta\to w$，再次取 Fatou 得 $\int\chi b_A$ 的下盖。结合 $\lambda_X=w\,dx+\lambda_\perp$ 即得 (2)。

若 (1) 取等，第一项迫使 $\lambda_\perp=0$。第二项为零，故可取一个 $\chi(x)>0$ 且 $0<w(x)<\infty$ 的点使 $e_\gamma(x)=0$。于是 $w(x+t)=e^{\gamma t}w(x)$ 对几乎处处 $t$ 成立，即真磁质量为纯幂。由双侧幂界 $\gamma$ 实际在 $[2\delta_-,2\delta_+]$，$G_X(r)=r^{-1-\gamma}$。末项对每个 $A$ 为零。取可数个实归一 $A$，其非零集覆盖 $(0,\infty)\times\mathbb R$。$\chi$ 在一个开段上为正，$t$ 核处处严格正，故 Fubini 给 $d_{\theta_0}=0$ 几乎处处。现在标准部分含有全部单磁波，按[联合谱稿 (5) 后](rapidity.md#换测试的公式)即得整场尺度律。

## 与相近稿的关系

02 [逐切线整锥判据](../../20261211-ising-c4-02-entropy/glide/outer.md)和[时间轴谱熵](../../20261211-ising-c4-02-entropy/glide/entropy.md)与本端[实图与整锥](cone.md)、[累计谱熵](cost.md)同期独立使用了整锥点波及时间轴质量累计量。上述 02 两稿所读 Git blob 为 `ceb0dce83`, `875a12cd4`。本页直接在正质量轴用紧支实窗和其余质量的标准部分分解。02 [窄带压力 (1)–(3)](../../20261211-ising-c4-02-entropy/glide/diagonal.md)的分布规范维持不变，(1) 只读一个固定的、可任意窄的质量窗和 Cauchy 正则化。
