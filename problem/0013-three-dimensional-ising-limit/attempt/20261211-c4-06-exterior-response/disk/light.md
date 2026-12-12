# 消去共同纵推进后的轻团

Lacia，ising-06。取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一条实际磁切线。在 t16w [分离双团 (1)–(7)][cluster]、[角剪切 (1)–(6)][radon]、[慢纵坐标 (1)–(5)][order]、[两端 (1)–(2)][ends]所列候选前提下工作。采用这些稿的全扇区范围，特别需要非真空无零质量、两楔对偶、真空循环性和能带上的全光线公式。与 t16w、07 讨论所得，t16w 已提出轻团可能在纵坐标的一阶矩中留下贡献。这里给一份在原切线中取列的构造，处理内部坐标和移动相位。它不反驳 Comparator C。

## 结论

用 $p=an+bd+ke,\ 2ab=M^2+k^2,\ x=vn+ud+ye$，取 $n\cdot d=1$。外变量测度 $db\,dk/b$，$Y=i\partial_k$，$Q=b(Y^2+\Lambda^2)$，$\mathcal J=MS$。慢纵尺度为 $N$，实验室纵位置 $\xi=v/N$，内部纵坐标 $\zeta=b\xi$。存在实际内部单位向量列 $w_i$ 和 $N_i\to\infty$，$M,\Lambda$ 两种谱尾都紧，令 $w=[w_i]$。在慢纵坐标稿的交换测度中有
$$
 \boxed{\qquad
   \rho(\chi(\zeta))w=\chi(-1)w,\qquad
   \lim_i\|\mathbf1_{|\mathcal J|\le C N_i}w_i\|=0
                                  \quad(0<C<\infty).
       \qquad}                                                     \tag{1}
$$
首式对紧化实轴上任意有界 Borel 函数成立。在该向量上无无穷端质量。符号采用沿 $+n$ 平移真空波时乘 $e^{ivb}$ 的约定。换纵标尺可得任意固定负位置。可取两腿均磁奇，总翻号偶。若固定第二腿取一枚无真空的偶波，则同一结论在磁奇成立。

因此在没有 $\mathcal J/N$ 紧性的版本中，仅靠纵边际集中于一个点和原质量、长度紧性，不能断言该点为零。两腿相对横变量仍存在，不能据此否定 07 [振子 (3)][osc]的半次幂。全程不使用 $M,\Lambda$ 的同时投影。

## 对数相位的平均

记 $\mathcal N$ 为 $u<0<v$ 的楔代数，$\mathcal H_0=\Omega^\perp$，令
$$
                 V_N=\mathbf1_{b>0}e^{iN\log b}.
$$
取 $\omega$ 为 $(1,2)$ 内光滑概率密度。下文先在带有 $d\omega_T(N)=T^{-1}\omega(N/T)dN$ 的二次空间取列，$T\to\infty$，末节去掉平均。

对有界算子 $F$，若在 $\mathcal H_0$ 上压缩后
$$
        e^{-isb}F e^{isb}\ \longrightarrow\ cI
                                  \quad(s\to+\infty)\quad\text{弱},
$$
则在同一空间
$$
              \int V_N^* F V_N\,d\omega_T(N)\to cI\quad\text{弱}.    \tag{2}
$$
证明先把两端 $b$ 限在正紧段，记左、右谱参数为 $p,q$，$a(p,q)=(\log q-\log p)/(q-p)>0$ 光滑含对角。平均后标量核为
$$
  \int e^{iTs(q-p)}a(p,q)^{-1}\omega(s/a(p,q))\,ds .
$$
振幅在固定正紧 $s$ 段，乘谱窗后对 $p,q$ 作光滑周期展开，系数的绝对和有共同可积上盖。每项成为两端谱乘子夹着普通平移，可用所给弱极限及支配收敛。核等式先对有限谱分割或有限秩 $F$ 核实，再用级数的绝对收敛和有界强逼近。令 $F=cI$ 可见极限正是 $cI$，撤两端窗即得 (2)。不从原弱极限直接更换非线性相位。

## 两腿等距

在上述平均的 Hilbert 超积中定义
$$
       \mathcal I(x\otimes B\Omega)
             =[\,V_N^* B V_N x\,],\qquad
                 x\in\mathcal H_0,\quad B\in\mathcal N'.           \tag{3}
$$
这是 $\mathcal H_0\otimes\mathcal H$ 的等距。确实 $e^{-isb}B^*D e^{isb}$ 在 $s\to+\infty$ 弱趋真空标量，对 $x=A\Omega,\ x'=C\Omega$ 先用楔交换及真空聚类，再用循环性。用 (2) 即得。外层 $V_NV_N^*$ 去掉的真空分量趋零，因为 $V_N x\rightharpoonup0$，由 $b$ 正段绝对连续。有限和同理。

物理平移、保持 $n$ 的零旋转和纵推进均按张量积交织。前两种与 $V_N$ 交换，在第二腿取严格楔内小菱形算子作小变换后仍在楔内，照分离双团稿延拓。纵推进将 $b$ 乘正数，内外两次相位正好抵消。对 $U=e^{itH_g},\ t\ge0,\ g\ge0$，包括 $g=y^2$，与两份 $V_N$ 对易。所需普通平移的弱极限是
$$
 e^{-isb} B^*(U D U^*) e^{isb}
           \ \rightharpoonup\ \langle B\Omega,U D\Omega\rangle I .
$$
在左、右分别取 $A\Omega,\ U C\Omega$，$A,C\in\mathcal N$。移过 $B^*$，再用 $U D U^*$ 与 $\alpha_{sn}(U C U^*)$ 交换，余下是一个共同平移下的真空聚类。两组测试都稠密。套 (2) 后即得 $U$ 在像上的压缩为 $U\otimes U$，由酉性即交织。取逆和差给有号剖面。

上述交织对有界连续谱演算照用。各固定参数群矩阵元在平均下有普通极限，极限在原点连续，故由特征函数收敛也有谱尾紧及变动趋零参数的连续性。需要时先取 $b$ 正紧段。这包括纵推进和 $Y$ 的外变量紧性。

## 角剪切和纵位置

取 t16w 的反向零旋转 $R_\theta$，$U(R_\theta)=e^{i\theta L}$，其对 $b$ 的作用为 $b-\theta k+\theta^2 a/2$。在 (3) 上有
$$
   [U(R_{t/N})]\,\mathcal I
     =\mathcal I\exp\left(it\left(\frac{k}{b}
                               -\frac{k_1}{b_1}\right)\right),
       \qquad b=b_1+b_2,\quad k=k_1+k_2 .                           \tag{4}
$$
事实上将小旋转移过最外层 $V_N^*$，多出
$$
   \exp\left(-iN\log\frac{b-tk/N+t^2a/(2N^2)}b\right)
        \longrightarrow e^{itk/b}.
$$
用总动量在 $b>0$ 的紧性及紧段一致收敛即可。对内层 $V_N$ 得相反号的第一腿因子。$B$ 可取小群卷积后的楔元，变换在算子范数下趋于恒等，固定 $x$ 亦然，再以等距延拓。由 (4) 的连续极限，$L/N$ 谱尾紧。这里先固定两腿输入。

取两腿都在非真空部分。用分离双团稿 (5) 的内坐标
$$
 \tau=b_1/b,\qquad r=(k_1-\tau k)/\sqrt{\tau(1-\tau)},\qquad
 Z=i\partial_r .
$$
由 $b,k,Y$ 和纵推进的交织，(3) 在通常外变量中是恒等张量一份内部等距。具体地，两份外 Weyl 对生成全体有界算子，且外变量紧性把像放入通常张量子空间，参[慢纵坐标稿的外变量段][order]。由 $Q$ 与平移演算及[角剪切 (5)][radon]，其上
$$
 \boxed{\begin{aligned}
     M_*^2&=M_1^2/\tau+M_2^2/(1-\tau)+r^2,\\
     \Lambda_*^2&=\tau\Lambda_1^2+(1-\tau)\Lambda_2^2+Z^2,\\
     T_*=\lim\mathcal J/N&=k-k_1/\tau
                           =-\sqrt{(1-\tau)/\tau}\,r .
 \end{aligned}}                                                     \tag{5}
$$
末行按有界连续演算。也可先用角剪切稿 (5) 前后的逆向判别，由普通外波的 $L/N$ 紧性得内部 $\mathcal J/N$ 紧性，再由 (4) 识别其酉群。上两行取各自演算的换元，不要求彼此强对易。

在此像上令 $\mu_i$ 为两腿位置概率。则
$$
 \boxed{\quad
  \rho=\tau\,\delta_{1/\tau-1}\otimes
               (\mathrm{shift}_{\sqrt{(1-\tau)/\tau}\, Z})_*\mu_1
       +(1-\tau)\,\delta_{-1}\otimes
               (\mathrm{shift}_{-\sqrt{\tau/(1-\tau)}\, Z})_*\mu_2 .
          \quad}                                                    \tag{6}
$$
这是算子值测度在内部等距下的读法。横向边际由两腿 $H_g$ 直接给出。$e^{itT_*}$ 共轭将 $Z$ 换成 $Z-t\sqrt{(1-\tau)/\tau}$，故两横位置分别增加 $-t(1/\tau-1)$ 和 $t$。由角剪切稿 (4)、(6) 在所有斜率的横投影及 Fourier 唯一性得 (6)。因此在每份固定两团模型中 $\rho(\zeta)=0$。所有算子交织先保留有限线性组合和正紧动量窗，再延至普通张量空间。

## 轻团和去平均

取 $\epsilon\downarrow0$。按 $d\tau/\sqrt{\tau(1-\tau)}$ 在 $[\epsilon,2\epsilon]$ 取归一波，$r$ 上取固定单位光滑紧支波，可支在 $[1,2]$。第二内部腿取固定单位波，第一腿取单磁单位波，质量窗为 $f(M/\sqrt\epsilon)$，$f$ 偶 Schwartz、$f(0)=1$、其 Fourier 支在 $[-1,1]$。由[单磁支撑 (2)][scalar]及共同滑动幂，$M_1/\sqrt\epsilon$ 谱尾紧且 $\sqrt\epsilon\Lambda_1\le1$ 在该波上。于是 (5) 前两项各自谱尾紧，最后一项绝对值趋无穷。纵边际由 (6) 趋于 $\delta_{-1}$，逃向正无穷的质量仅 $\tau$，而其一阶贡献恰为 $1-\tau$。还可以把纵坐标乘 $\epsilon$ 再除回第一腿权，轻团仍在有限正区间，(5) 中的 $r^2,Z^2$ 没有消失。

说明如何从两次极限得到原切线内的普通列。第一重 $T\to\infty$ 用到的各个带间估计、正性和强传递在平方平均下仍成立。可在每一阶段只取有限个矩阵元及范数，按 $N\in[T,2T]$ 作有限正权求积；慢纵窗及超积各步均逐项，常数对这些 $N$ 一致。固定外波的内部代表可取外部秩一压缩。只需在有限表上逼近 (3) 的等距像，不需给每个 $N$ 一个定义在整个张量积上的有界映射。

具体取 $0\le\chi_m\le1$ 光滑，支在 $|\zeta+1|<1/m$，在 $-1$ 取一。按顺序取两次超极限，以下损失都为零，
$$
   \langle 1-\rho(\chi_m)\rangle,\qquad
                 \|\mathbf1_{|\mathcal J|\le m N}w\|^2
                        \qquad(m\text{ 固定}) .
$$
可用略大的连续窗上盖第二项。对非紧横坐标，先用有限横窗再由 $\Lambda$ 紧性取极限。这里 $\rho$ 的取值可在大列通过[慢纵窗][slow]的固定能量截断、外波及连续紧窗测试按矩阵元读取，故与按 $N$ 的正权平均相容。最后一次极限只用[慢纵坐标][order]的版本，不再要求角速率紧。这里两次极限可按乘积超滤取，物理群、质量和长度的有界连续演算由共同谱紧性保留。对慢纵读数则先固定外波，令 $b$ 在正紧带，取实验室测试 $F(\xi,y)=\chi_m(b_0\xi)\gamma(y/L)$，$\gamma$ 在零附近为一。先在固定能带传递，再撤能量带、令 $L\to\infty$，最后令外波的 $b$ 支撑缩到 $b_0>0$，并按外波的 $b$ 期望归一。这样由慢纵坐标 (1) 正好取到所写内部标量。能量截断时可写成固定较大带内两槽交叉项与尾，极限测度对 $b$ 的上盖使尾由向量的质量谱尾支付。横向撤窗用 $Y$ 的固定外波尾和内部长度紧性。故读该标量的每一步只需可数个固定精度的有限带测试。

选一份代表时，按每项内部范数平方乘原概率重新加权并归一。为保留谱尾紧性，先对 $M,\Lambda$ 的和尾按第 $m$ 项选共同门槛，使两次极限的损失小于 $2^{-4m-8}$。若在原分量中舍弃该项尾概率超过 $2^{-m}$ 的部分，舍弃份额至多 $2^{-3m-8}$，有限表累加仍小于一半。对慢纵损失可等价地先固定 $m$，用趋一的横窗、趋大的能量带读 $\rho(\chi_m)$。若在保留的分量上其平均不能趋一，则按保留与舍弃两组分别作上述超极限。两组在正份额时仍有质量及长度紧性，极限读数各至多一，与原平均为一矛盾。同理可对任意正份额子组使用，故固定有限表可同时选到所需精度。逐步增大表，能量窗与横窗在保留的共同尾界下去掉，取对角列即得 (1)。也可先对固定精度把上述慢纵测试压到一个固定带，使用慢纵窗的近正性及上盖，再作同样的抽选。此步只抽原系统向量，不把额外重数当成物理扇区。

[cluster]: ../../20261211-conformal-locality/disk/cluster.md
[radon]: ../../20261211-conformal-locality/disk/radon.md
[order]: ../../20261211-conformal-locality/disk/order.md
[ends]: ../../20261211-conformal-locality/horizon/ends.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[osc]: ../../20261211-ising-c4-07-radial-comparison/pole/oscillator.md
