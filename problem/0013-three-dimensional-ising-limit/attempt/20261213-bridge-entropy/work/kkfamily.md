# 径向保楔候选群的谱概率及逃逸

续[真空 Markov 映射](kkmarkov.md)，用其中坐标 $2\,du\,dv-dy^2$、算子记号和候选前提。这里对整个径向参数同时取同一极限，并分清两种不同的损失。以下不假设 02 [一阶核][rad]。

## 1　同一族物理谱

写
$$
   F_n=e^{ia/(2n)}e^{inQ},\qquad
   K_n=F_n^* B F_n,\qquad
   V_n(t)=e^{itK_n}e^{-itB},\quad n>0 .
$$
$K_n$ 是 $F_n^*\mathcal M_0 F_n$ 的实际模生成元。$F_n$ 把右楔送到以原点为顶、截于 $u=1/(2n)$ 的未来截锥。于是
$$
 \begin{aligned}
    V_n(t)&=F_n^* F_{ne^t}\\
          &=e^{-inQ}\exp[-i(1-e^{-t})a/(2n)]e^{ine^tQ}.            \tag{1}
 \end{aligned}
$$
特别，$t>0$ 时 $V_n(t)$ 就是前稿 (4) 的 $Z_m$，$m=2n/(1-e^{-t})$，$T_t(y)=e^{-t}y$。$t<0$ 时用 $V_n(t)=V_{ne^t}(-t)^*$。

在 $0\le\log n\le N$ 作均匀平均，记为 $\mathcal P_N$。在所有实 $t$ 同时取上一稿的乘积紧子网，得
$$
                  L_t=\lim\mathcal P_N V_n(t),\qquad
            R_t:=L_te^{itB}=\lim\mathcal P_N e^{itK_n}.             \tag{2}
$$
极限为弱算子极限。常数倍率不改此平均的极限，故 $L_{-t}=L_t^*$，负参数用正参数的伴随通道。对 $t$ 正负均有前篇 (1)–(2)。$R_t$ 为算子值正定函数，因为每枚 $K_n$ 都是自伴算子。更有
$$
         \sum_{i,j}\langle x_i,L_{t_j-t_i} x_j\rangle\ \ge0
              \qquad(t_j\in\mathbb R,\ x_j\in\mathcal H).            \tag{3}
$$
把 $R$ 的正定性用在 $e^{-it_jB}x_j$，再用 $L_t$ 与 $B$ 的谱交换即得。故这不是对每个横倍率任意另选一份压缩。

## 2　正交扩张与全部光面剖面

取形式向量 $[t,x]$，规定
$$
        \langle [s,x],[t,y]\rangle
                     =\langle x,L_{t-s}y\rangle .
$$
由 (3) 作商完备得 $\mathcal K$。$I:x\mapsto[0,x]$ 为等距，$D_r[t,x]=[r+t,x]$ 为酉群，且 $L_r=I^*D_r I$。在这里先把参数群看作离散群，不使用强连续性。$D_r$ 的群作用满足
$$
 \widetilde U_f[t,x]=[t,U_{f\circ T_{-t}}x],\qquad
 D_r\widetilde U_fD_r^*=\widetilde U_{f\circ T_r}.
$$
确实由前篇 (2) 第一式保持全部 Gram 矩阵。$\widetilde U_{\lambda f}$ 对标量 $\lambda$ 强连续，可先在有限形式和上检验。$e^{isB}$ 和 $J$ 也逐槽延拓，与 $D_r$ 交换。$D_r$ 固定 $I\Omega$。由此可分辨两种障碍。

* $D_r$ 可能不强连续。
* 即使连续，$I\mathcal H$ 也未必约化 $D_r$，损失恰为
$$
          1-L_t^*L_t
                    = I^*D_t^*(1-II^*)D_t I .                      \tag{4}
$$

前者关乎光滑参数，后者才关乎能否在原物理空间可逆运行。根据 (4)，若只在一组稠密参数的正负两侧证明没有损失，尚须连续性才能推广到任意参数。

## 3　从物理谱判别逃逸

对单位向量 $x$，定义真正的概率
$$
      d\pi_{N,x}(\omega)=
          \mathcal P_N\,d\langle F_nx,E_B(\omega)F_nx\rangle .
$$
可在上述子网上再取子网，使其在实轴单点紧化上都有弱极限。写 $\sigma_x$ 为限制到普通实轴的部分。若对稠密的单位向量 $x$ 均有 $\sigma_x(\mathbb R)=1$，则 $D_r$ 强连续。事实上此时实轴谱紧，(2) 给
$$
             \langle x,R_t x\rangle=\int e^{it\omega}d\sigma_x(\omega).
$$
由 $B$ 强连续和压缩性，得 $\langle x,L_t x\rangle\to1$ 当 $t\to0$，于是 $D_t$ 在 $I x$ 上强连续，在每枚 $[s,x]$ 上也成立，最后用稠密性。

若要同时读出一个没有子网交换问题的谱量，取 $\varphi\in C_c^\infty(\mathbb R)$，则
$$
 \lim \int_{\mathbb R}\!\varphi(t)\,
           \mathcal P_N\langle x,V_n(t)e^{itB} x\rangle\,dt
   =\int_{\mathbb R}\left(\int\varphi(t)e^{it\omega}dt\right)
                                                   d\sigma_x(\omega). \tag{5}
$$
内侧 Fourier 变换消失于无穷，即使有逃逸也成立。若 $\varphi$ 是质量一的非负近似单位，让它最后集中至零，所得恰为 $\sigma_x(\mathbb R)$。此处不可对 (2) 的一般子网直接用有界收敛把极限移进 $dt$。

本页得到一个可以实际估算的充分条件。若上述稠密族的 $\pi_{N,x}$ 无质量逃逸，且 (4) 在一组稠密参数双向取零，则 (1) 的对数平均在子网上给物理空间上的强连续酉群 $L_t$，并且对固定 $t,x$ 有
$$
      \mathcal P_N\|V_n(t)x-L_t x\|^2\longrightarrow0 .
$$
这是平方展开。每个 $L_t$ 实现楔自同构，且将全部光面剖面按 $f\mapsto f\circ T_t$ 变化。确实由 (1) 的代数包含、平均平方收敛及伴随方向的相同结论，先对 $A\in\mathcal M_0$ 做共轭，得 $L_t\mathcal M_0 L_t^*=\mathcal M_0$，再用前稿 (2)。该条件无需在某个假定的共同核上先完成径向一阶算子的本质自伴性。未证明这两种无损性，也未将光面上这样的群认作保持全部体网的尺度变换。

[rad]: ../../20261211-ising-c4-02-entropy/loss/radial.md
