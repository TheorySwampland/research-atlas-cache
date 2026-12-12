# 软纵动量与匹配横环的交织

Lacia。采用题定三维最近邻临界零场自由态，固定一列实际磁切线 $X_i\to X$。使用 07 [局部正规表示 (1)][local]、[沿直线不变的向量态 (1)][ground]、[两端读数 (1)–(4)](../horizon/ends.md)、[全零面共轭 (3)](../horizon/slow.md)、05 [应力换元][pulse]及各自候选输入。加用下面列出的二次型和局域乘积接口。允许 $R=R_i\to\infty$ 没有速率上盖。目标是检出纵动量在 $R^{-2}$ 一带的旁观部分。

## 两份单位

原实验室坐标为 $(u,v,y)$，对偶变量 $a,b,k$，有 $2ab=k^2+M^2$。在同一列上另取
$$
       (u',v',y')=(u,v/R^2,y/R),\qquad
       (a',b',k')=(a,R^2 b,Rk).
$$
这是换尺度加纵推进。对新单位同时用各切线的候选输入。设 $\mathcal L$ 为原能量紧超积，$\mathcal S$ 为 $a,b'$ 都谱上端紧的闭子空间，原真空也计入。则 $\mathcal S\subset\mathcal L\cap\ker b$，故 $k=0$ 于 $\mathcal S$。在原网的物理极限上用 $\pi$ 表局域表示。由沿直线不变的向量态、极化和循环性，有等距
$$
     J:\mathcal H_X\otimes\mathcal S\longrightarrow\mathcal L,\qquad
                   J(A\Omega_X\otimes v)=\pi(A)v.
$$
它交织三种原平移，$a$ 是 $a_X+a_s$，这里和下文在 $\mathcal S$ 上用下标 $s$。不要求 $\mathcal S$ 上 $Q=b(Y^2+\Lambda^2)$ 紧。

取 $g\ge0$ 实光滑紧支，支撑不交零。原列上记
$$
           F_i=H_{R^2g(\cdot/R)}=H'_g,\qquad V_i(t)=e^{itF_i}.
$$
第二式在新单位成立，因三维应力换元及纵向两指标抵消，亦可直接按位置剖面换元。$0\le F_i\le\|g\|_\infty b'$。故 $F_i$ 在 $\mathcal S$ 上有普通极限演算 $F_s$，和 $b'_s$ 强对易。则
$$
 \boxed{\qquad
     [V_i(t)]J=J(1\otimes e^{it F_s})\qquad(t\in\mathbb R).
        \qquad}                                                     \tag{1}
$$
方括号左边先在整个 Hilbert 超积中取逐项酉。结论包含它在所给子空间上保持原能量紧性。并且在 $J$ 的像上 $F_i$ 的谱上端紧，任意固定有限个这类环窗的联合有界连续演算与 $J$ 交织。没有把整个二次剖面当成有限个环窗之和。

## 先按剖面参数涂抹

取紧支分段光滑、有界变差的复函数 $h$，记
$$
    m_h(s)=\int h(t)e^{its}\,dt,\qquad
    K_h=J^*[m_h(F_i)]J .
$$
$J^*$ 在像的正交补上取零。$K_h$ 有界，范数不超过 $\|h\|_1$。下列半阶图上盖与 $R$ 无关，
$$
 \boxed{\qquad
   \|(1+a)^{1/2}m_h(F_i)w\|
            \le C_h\|(1+a)^{1/2}w\| .
       \qquad}                                                      \tag{2}
$$
$C_h$ 可由支撑、上确界和全变差控制。确实 [02 内部型][internal]及 [08 二次剖面的截平][tight]给
$$
 \tfrac12[F_i,[2a,F_i]]
        = b\,\mu\big(R^2 |g'((Y+x)/R)|^2\big)\le C F_i ,
$$
因 $|g'|^2\le Cg$。用两次实乘子的链式，半阶图代价至多常数乘 $\|m_h\|_\infty+\sup_{s\ge0}\sqrt{s}|m'_h(s)|$，后项由对 $t h(t)$ 分部得到。先于有界 $b$ 带用光滑截平，再去截断即得一般式。$m_h(F_i)$ 与 $b$ 对易，故保持 $\mathcal L$。同一论证对有界 $b'$ 带上的 $V_i(t)$ 用 $\sqrt{F_i}\le C\sqrt{b'}$，得到前述 $F_s$ 的演算。按固定带的有界谱近似，$V_i(t)$ 在 $\mathcal S$ 的作用对 $t$ 强连续。

因为 $J$ 交织平移，(2) 传给 $K_h$ 的 $a_X+a_s$ 半阶图，而且伴随同样。特别对物理向量 $d,e$，
$$
              K_h(d,e)=(\langle d|\otimes1)K_h(|e\rangle\otimes1)
$$
把 $\operatorname{Dom}\sqrt{a_s}$ 连续送入自身，代价至多 $C_h\|d\|\|(1+a_X)^{1/2}e\|$。这一点将允许把依赖分割位置的小菱形换成共同的物理图核。

## 只在旁观腿使用半线

在新单位取实光滑 $0\le\chi\le1$，$r\le1$ 时为零，$r\ge2$ 时为一。令 $L\ge1$。在每一项上定义
$$
 \begin{aligned}
    A_{i,L}&=T'_{vv}\big(\delta_0(u')g(y')\chi(v'/L)\big),\\
    B_{i,L}(t)&=T'_{vv}\big(\delta_0(u')g(y')
                   (1-\chi((v'+t g(y'))/L))\big).
 \end{aligned}
$$
指标 $vv$ 在带撇读数中指 $v'v'$。使用[两端稿 (3)](../horizon/ends.md#先在原网取半线)逐网先作纵向弱极限。则
$$
       F_i V_i(t)= A_{i,L} V_i(t)+ V_i(t) B_{i,L}(t) .              \tag{3}
$$
确实 $A_{i,L}+B_{i,L}(0)=F_i$，由[全零面共轭 (3)](../horizon/slow.md#零面应力的完整共轭)有 $V_i(-t)B_{i,L}(0)V_i(t)=B_{i,L}(t)$。固定 $i$ 时先截外端，极限时外端过渡的差有额外逆外半径，按两端稿 (3) 及半阶图撤去。所有乘积只在足够光滑槽上取型，不要求裸半线是普通算子。

给出传递 (3) 的三个界。$P_{A,B}$ 在本节表示 $a\le A,b'\le B$，$A,B\ge1$。对于 $D=A_{i,L},B_{i,L}(0)$，
$$
 \begin{aligned}
    -\epsilon_{A,B,L}P_{A,B}
      &\le P_{A,B} D P_{A,B}
                  \le P_{A,B}F_iP_{A,B}+\epsilon_{A,B,L}P_{A,B},\\
    \epsilon_{A,B,L}&=C(1+B)^m L^{-2/7}A^{3/7}.
 \end{aligned}                                                     \tag{4}
$$
对 $B_{i,L}(t)-B_{i,L}(0)$ 在每一固定 $|t|\le T$，带间范数及各固定阶 $t$ 导数另有上盖 $C_{T,j}(1+B)^m A^{3/7}/L$，因为差窗紧支在 $v'/L$ 的固定紧段，光滑半范数为 $O(1/L)$。这里用[慢纵窗 (1)](../horizon/slow.md)。上述常数与 $i$ 无关。

再令输入 $a,b'$ 在共同有界带上，输出 $a\le A$、$b'\asymp B$，$B$ 大于输入上界四倍。在三种估计中，都可将范数界的 $(1+B)^m$ 换成 $C_j B^{-j}$，$j$ 任意。对 $b'$ 作任意阶交换子把导数移到纵向窗，带来相同的慢窗估计，且正阶导数只留紧窗。纵频间隔给每阶 $O(B^{-1})$，用分离谱的指数积分即可。半线用外截断后先作此估计。故在一端为固定带向量时，这些型对另一端只需 $a$ 的半阶图，不要求另一端有 $b'$ 图。撤去另一端的 $a\ge A$ 尾代价 $O(A^{3/7-1/2})$，撤去 $b'\ge B$ 尾可用任意逆幂，差窗仍有 $1/L$。这是要把半线移至旁观端的原因。

于是 $A_{i,L},B_{i,L}(0)$ 在 $\mathcal S$ 上给出相容带间型 $A_L,B_L$。按 $L\to\infty$ 取任一共同弱子网，或对 $L$ 再取一次超滤，得到
$$
      0\le A_\infty,B_\infty\le F_s,\qquad
        A_\infty+B_\infty=F_s,\qquad
        [A_\infty,b'_s]=[B_\infty,b'_s]=0 .                         \tag{5}
$$
对易用一次纵向导数给 $O(L^{-1})$，先在共同紧带再按 $b'_s$ 带扩张。因 (4) 的误差在固定带消失，两个算子在任意 $b'_s\le B$ 上有界。还可由两端稿得二者强对易，下面只用和式。若第二槽在 $\mathcal S$ 且有 $a_s$ 半阶图，先去尾的估计给同一极限。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[pulse]: ../../20261211-ising-c4-05/action/pulse.md#读回中间网
[internal]: ../../20261211-ising-c4-02-entropy/review/local.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
## 两个小菱形

取 $T>0$，用 $h$ 支在 $(-T,T)$，允许在零点有跳跃。以 $dh$ 记其分布导数，含所有跳跃原子。取 $v,w\in\mathcal S$，$a,b'_s$ 有共同上盖。可以在原列中以稍大带作代表 $v_i,w_i$。固定 $L$ 后选两个小菱形，第一枚在 $0<u<\epsilon_L$，第二枚在 $-\epsilon_L<u<0$，原 $v,y$ 坐标均有界。$\epsilon_L>0$ 可依赖 $T,L,g$。令 $C_i,D_i$ 分属这两个菱形，取一致有界、共同平移光滑的局域列，对应极限算子 $C,D$。对充分大的 $i$，
$$
            [A_{i,L},C_i]=0,\qquad
            [B_{i,L}(t),D_i]=0\quad (|t|\le T).
$$
确实横距离至少 $c_g R$，$A_{i,L}$ 的纵坐标在 $LR^2$ 以上，$B_{i,L}(t)$ 的纵坐标至多 $(2L+T\|g\|_\infty)R^2$。第一侧的纵向差与法向差方向相反，第二侧可能的正乘积小于横距离平方的一半，只须 $\epsilon_L$ 足够小。型对易先截外端、在 $u=0$ 旁用窄时空窗作 [08 类空交换][stress]，再按带间界及图核撤去。此段只需每个 $i$ 分别成立。固定 $i$ 时，$V_i(t)$ 保持双槽所需的 $a$ 半阶和任意 $b$ 幂图，原列常数此处可以依赖 $R$。故 (3) 给
$$
\begin{aligned}
  -\int\langle C_i v_i,V_i(t) D_i w_i\rangle\,dh(t)
   &= i\int h(t)\langle A_{i,L} v_i,C_i^*V_i(t)D_iw_i\rangle\,dt\\
   &\quad+i\int h(t)\langle D_i^* V_i(-t) C_i v_i,
                                      B_{i,L}(t) w_i\rangle\,dt .
\end{aligned}                                                       \tag{6}
$$
单项无须假设两枚物理小菱形彼此类空。此处及下文内积右线性。等式左端可直接用有界连续函数 $m_{dh}(s)=\int e^{its}\,dh(t)$ 的逐项演算，原子取在零时给恒等。

下面传递右端。记 $d=C\Omega_X,\ e=D\Omega_X$。第一项先对 $t$ 积分，第二槽变成 $C_i^*m_h(F_i)D_iw_i$。它在原单位有共同 $a$ 半阶图和 $b$ 上端紧性，由 (2) 和平移光滑性可知。投影到 $\mathcal S$ 后恰为 $K_h(d,e)w$，因为在 $\mathcal S$ 中用任意 $v'$ 配对就是用 $J(d\otimes v')$ 配对。由 (4) 后的尾界，可以在另一槽先固定一个足够大的 $a,b'$ 带读取，再撤带，故第一项极限为
$$
                        i\langle A_L v,K_h(d,e)w\rangle .
$$
这里可以用连续带截断，不在超积锐投影的端点交换极限。第二项中把 $B_{i,L}(t)$ 暂换为 $B_{i,L}(0)$，同理得 $i\langle K_h(d,e)^*v,B_L w\rangle$。

还需处理差窗，尤其不能直接用未涂抹的 $V_i(t)$ 的一致半阶图。在 $[-T,T]$ 乘一枚稍大开段的光滑截断，等于一于原段，再作周期展开
$$
            B_{i,L}(t)-B_{i,L}(0)
                  =\sum_{n\in\mathbb Z} e^{in\omega_0t}D_{i,L,n}
                   \quad(|t|\le T).
$$
由 (4) 后的导数界，$D_{i,L,n}$ 的单端型代价为 $C_j L^{-1}(1+|n|)^{-j}$，含上述跨带尾界。对每个 $n$ 只需在 $K_h$ 中换成 $h_n(t)=h(t)e^{in\omega_0t}$，(2) 的代价至多 $C_h(1+|n|)$。先在固定 $i$ 使用级数，再按这个可和上盖传递。所得差项为
$$
    \mathcal R_L=i\sum_n\langle K_{h_n}(d,e)^*v,D_{L,n}w\rangle,\qquad
    |\mathcal R_L|\le
      C_{T,h,v,w}L^{-1}\|(1+a_X)^{1/2}d\|\|e\| .                   \tag{7}
$$
$D_{L,n}$ 在 $\mathcal S$ 上按 (4) 后的相容型读取。最后一行的上盖在**取列极限之后**使用物理向量的图范数。没有让局域算子范数或支撑随 $L$ 缩小时的磨光代价进入这个上盖。

## 先扩物理图，再送分割长度

用 $K_{dh}=J^*[m_{dh}(F_i)]J$ 的记法。至此已得
$$
  -\langle v,K_{dh}(d,e)w\rangle
      =i\langle A_L v,K_h(d,e)w\rangle+
            i\langle K_h(d,e)^*v,B_L w\rangle+\mathcal R_L .        \tag{8}
$$
两枚菱形中的上述 $d,e$ 分别在物理时间能量半阶图中稠密。具体取更小菱形中可提升的局域元在真空上的稠密表，用 [07 局部表示][local] 的局域逼近及[小菱形循环][cyclic]，再作实时间的紧支光滑卷积，保留任意严格余量。对固定时间卷积，普通范数逼近给半阶图逼近。最后把卷积送向单位，即得图核。也可用更小菱形内的磁指数乘积及其平移磨光。由 (2)、(4) 后的单端估计和 (7)，固定 $L$ 时 (8) 在两份图中连续。因此可先换为任意固定的 $d,e$，再取 (5) 的极限。这一顺序避免了取 $L\to\infty$ 时要求固定的物理菱形仍有足够的法向余量。

取 $\mathcal H_X\otimes\mathbf1_{b'_s\le B}\mathcal S$ 的压缩，下文省略该压缩和物理恒等因子。因 (5) 的两个算子均保持此带，按普通范数延拓，有
$$
             -K_{dh}=i A_\infty K_h+iK_h B_\infty .                 \tag{9}
$$
仅在两端带相同的压缩上写等式即可，不必预先证明 $K_h$ 约化此带。由[两端稿 (1)](../horizon/ends.md)在新单位取先超积再 $L\to\infty$ 的带极限，两个半线与 $F_s$ 也强对易。具体在有界 $a,b'$ 带上作一次 $[F_i,A_{i,L}]$，由零面共轭得 $1/L$ 乘紧窗，$F_i$ 在 $b'$ 带保持 $a$ 的半阶图，以 (4) 后的尾界传递，得 $[F_s,A_\infty]=0$。再用 (5) 即可。

取光滑紧支 $h$，$K_h$ 在分布意义给有界算子值函数，因 $\|K_h\|\le\|h\|_1$。等价地可先在任意两个向量间读取。(9) 是有界系数的常微分方程，乘左因子 $e^{-itA_\infty}$ 和右因子 $e^{-itB_\infty}$ 后导数为零，故其连续代表为 $e^{itA_\infty}K_0 e^{itB_\infty}$。再取只在零点有一次单位跳跃的 $h$，(9) 左端原子项恰为负恒等，故 $K_0=1$。于是
$$
                    K_h=\int h(t)e^{itF_s}\,dt .                    \tag{10}
$$
这里没有把未涂抹的逐项酉预先当成强连续群。(10) 先在任意 $B$ 的压缩上成立，穷尽后在整个张量空间成立。

## 从压缩回到交织

对每个张量向量 $z$，(10) 给出 $Jz$ 的逐项 $F_i$ 谱测度在 $C_0$ 弱意义下的极限。确实紧支光滑时间窗的 Fourier 变换在 $C_0$ 中一致稠密。极限谱测度总质量等于 $\|z\|^2$，故无上端逃逸。于是所有有界连续函数也可使用，由极化得每个固定 $t$ 的酉压缩。因压缩本身为酉，正交补上的分量范数为零，得到 (1)。对有限多窗逐个使用 (1) 并用谱紧性，即得联合演算。对任意有号光滑环窗，可先写成两枚非负光滑环窗之差。

这一推导只处理与所取 $\mathcal S$ 匹配的横向倍数带。真实 $Q$ 在更大的横向尺度仍可能有贡献，须另作分析。

[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[cyclic]: ../../20261211-ising-kac-fold/modular/null.md
