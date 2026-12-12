# 同角稀疏站表的末端根与反向倍率

Lacia，ising-01。候选。复用 09 端[随机抽样 (4)–(6)][sample]的有限阶系数方法和[包络稿 (1)–(7)](envelope.md)。这页只读原格无权自旋和一周期内的末端根。这里的必要下界在**全部**有限站表上未证尖锐。没有实际运行抽样。

## 原格读数

给一张含 $N$ 个互异格站的表 $S$，记
$$
 t_j(S)=\text{特征函数 }E\exp\!\left(it\sum_{x\in S}\sigma_x\right)
              \text{ 的第 }j\text{ 个正根，计重数}.
$$
一个周期 $(0,\pi)$ 内恰有 $N$ 个根。事实上每站提取 $e^{-it}$ 后为 $e^{2it}$ 的 $N$ 次多项式，最高、最低项全正，全部根在单位圆，由有限自由图 Lee–Yang 后取耗尽；一不是多项式的根。整体翻号给
$$
                   t_{N+1-j}(S)=\pi-t_j(S)\qquad(1\le j\le N).
$$
取 $a,b$ 为正整数，$h=\log(a/b)$，记
$$
   L(a,b)=\sup_{S,\ 1\le j\le\lfloor N/2\rfloor}
                   \frac{t_{N+1-j}(b S)}{t_{N+1-j}(a S)},\qquad
   \Psi(s)=\sup_{x>0}
           \frac{\pi/2+\arctan(sx)}{\pi/2+\arctan x}.
$$
$L$ 读倒根的 $a$ 端除 $b$ 端。$Q$ 用[包络稿 (1)](envelope.md)的定义。则
$$
      \boxed{\qquad L(a,b)\ge\Psi\big(Q(-h)\big).\qquad}            \tag{1}
$$
与 $L$ 所读的倒根方向相反。即使 $L$ 加入站间最小距离的任意固定下界、标记数目的任意固定下界，或者先固定 $j$ 而在表长趋无穷后才对 $j$ 取上确界，(1) 仍然成立。它也下盖同一子格对的全部非负有限权、全部排名最坏比。

## 精确的抽样版

具体可只用一组共同样本。给定实际切线 $X$，用实半径 $R$ 和单位 $U_R\asymp 1/g(R)$ 实现 $X$。令
$$
           A=S_{\log a}X,\qquad B=S_{\log b}X.
$$
固定一枚非负光滑紧支概率窗 $f$、$r>0$ 和整数 $j\ge1$。从 $f$ 的格胞质量独立抽 $N=\lfloor rU_R\rfloor$ 枚站，记为 $S_R$。固定 $a,b$ 时先取 $R\to\infty$。有依概率收敛
$$
 \boxed{\quad
       \frac{t_{N+1-j}(b S_R)}{t_{N+1-j}(a S_R)}
        \longrightarrow
         \frac{\pi/2+\arctan(r\lambda_{j,B}(f))}
              {\pi/2+\arctan(r\lambda_{j,A}(f))}.
 \quad}                                                          \tag{2}
$$
两端用同一 $U_R$。任意固定间距 $D$ 以内有重复或近邻的概率至多 $C_f N^2(D+1)^3/R^3=o(1)$，由 $U_R\lesssim R^\beta,\ \beta<3/4$。故可条件于无近邻，或抽取达到 (2) 的确定表。甚至允许 $D=D_R$ 且 $U_R^2(D_R+1)^3=o(R^3)$。对 (2) 右边取遍 $X,f,j,r$ 的上确界，**正好**是 (1) 的右边。因为缩放 $\log a$ 后重定标对切线紧集是双射，$\lambda_{j,B}/\lambda_{j,A}$ 的上确界为 $Q(-h)$，而 $r\lambda_{j,A}$ 独立取遍正数。$\Psi$ 连续，见下节。

证明时暂允许重复。用 $l=a,b$ 及 $p_i$ 表抽样前格胞质量。$U_R\sum_i p_i\sigma_{li}$ 趋于 $S_{\log l} X(f)$，由分离核和近对角的一致可积性即可。具体也可将 $lp$ 的位置像在细格上摊成只占第 $l$ 子格的分片密度，其有依赖 $l$ 的共同有限上盖，测度弱收敛到保质量伸缩窗，二阶矩即给出与通常格胞近似的差趋零。Wick 传到复紧集。抽样稿所需的
$$
             U_R^4\sum_{i,k}p_i p_k G(li,lk)^2\le C_{f,l}
$$
由严格上幂 $4\beta<3$ 成立。令 $\xi_1,\dots,\xi_N$ 为所抽格站，取
$$
         P_{R,l}(z)=E\prod_{i=1}^N(1+z U_R\sigma_{l\xi_i}/N).
$$
按[抽样稿 (5)–(6)][sample]，每一个固定复紧集上，$P_{R,l}$ 与 $E\exp(z U_R\sum_i p_i\sigma_{li})$ 的差的上确界在站表概率二次范数中是 $O(N^{-1/2})$。所用常数只要求上述二点平方上盖。各自收敛蕴含共同收敛。$(0,\pi/2)$ 内的第 $j$ 根对应 $P_{R,l}(it)$ 的第 $j$ 个正实根 $t=(N/U_R)\tan t_j(l S_R)$，用每站的 $\cos t_j$ 提取式即可。有限排名的连续极限根按[正根严格性][phase]存在且单纯，故可以按序取极限。最后用 $\pi-\arctan(1/x)=\pi/2+\arctan x$，即得 (2)。

## 固定函数的端点

$0<s\le1$ 时 $\Psi(s)=1$。对 $s>1$，上确界在内部取到，随 $s$ 严格增，且 $1<\Psi(s)<2$。写
$$
 F(x)=\pi/2+\arctan x,\qquad
 \gamma=\max_{x>0}\frac{x}{(1+x^2) F(x)}
       =\max_{\pi/2<\theta<\pi}\frac{-\sin(2\theta)}{2\theta}.
$$
后一最大点唯一，由 $2\theta\in(\pi,3\pi/2)$ 的 $\tan(2\theta)=2\theta$ 给出。$x\mapsto\log F(e^x)$ 的头两阶导数一致有界，故 $\log\Psi(e^u)$ 在实轴 Lipschitz，且
$$
    \boxed{\quad
       \log\Psi(e^u)=\gamma u+O(u^2)\quad(u\downarrow0),\qquad
       \Psi(s)=2-\frac{4\sqrt2}{\pi\sqrt s}
                              +O(s^{-1})\quad(s\to\infty).
    \quad}                                                        \tag{3}
$$
第二式先取 $x=(2s)^{-1/2}$ 得下盖。若比值距二为 $O(1/\sqrt s)$，必有 $x=O(1/\sqrt s)$、$1/(sx)=O(1/\sqrt s)$。因此两端一致展开，亏量为 $(4x+2/(sx))/\pi+O(1/s)$，在该点取最小主项。等价地，对 $1<q<2$ 有
$$
       \Psi(s)\le q\quad\Longleftrightarrow\quad
               s\le\inf_{\pi/2<\theta<\pi/q}
                          \frac{\tan\theta}{\tan(q\theta)} .
$$
取 $\theta=F(x)$，当 $q\theta<\pi$ 时反解 $F(sx)\le q\theta$ 即可，其余角度无约束。

## 与 C 的衔接

取
$$
      d_+=\lim_{t\to\infty}t^{-1}\log B(-t),
       \qquad w_+(t)=\log Q(-t)-d_+ t ,
$$
$B$ 同[包络稿 (1)](envelope.md)。这是最大平均指数，正时间稿中的 $d$ 是最小者。[相邻两次检验 (2)](envelope.md) 对 $w_+$ 亦成立。只须在其 (4) 取平均时间 $[-T_i,0]$ 及达到 $B(-T_i)$ 的起点，所得全流不变概率使 $\int b(X,h)d\pi=-d_+ h$。支在固定集时选 $\Delta(P)=d_+$，仍用**原来的负端**出口 (7)，代入步长 $-t$。非固定支撑时同样用负端回返。由此 $w_+\ge0$，C 失败时 $w_+(t)\ge c t$ 对一切充分小 $t>0$ 成立。

因此
$$
 \begin{aligned}
      L(k,1)&\ge 2-C k^{-d_+/2} &&(k\to\infty),\\
      \liminf_{b\to\infty} b\log L(b+1,b)&\ge \gamma d_+ .
 \end{aligned}                                                     \tag{4}
$$
若 C 失败，第二式右边还可加一固定正常数。特别，证明第二式为等号足以得 C。若在 $L$ 中只用 (2) 的抽样极限再取上确界，则第二式为等号也为 C 所必需，因为此时 $Q(-t)=e^{d_+t}$。不要求判断趋零速度相对于 $R$ 多快，先固定 $a,b,j,f,r$ 取格极限即可。对全部有限站表的 $L$，即使 C 成立也没有声称该等号。至此未取得第二式的反向上盖。

[sample]: ../../20261211-ising-c4-09/coefficient/sample.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
