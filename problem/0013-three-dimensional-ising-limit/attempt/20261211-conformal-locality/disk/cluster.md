# 光线两端的张量积与高自旋

固定题定最近邻精确临界零场无限自由态的一枚实际切线 $X$。采用 t16x [楔对偶 (1)–(5)][wedge]、[小菱形循环][null]、02 [逐切线二阶矩 (1)][orbit]、08 [二次剖面 (1)–(2)][profile]与 07 [正质量标架][frame]各自的候选前提。包括非真空扇区没有零质量壳。以下只在同一条切线上工作。结论用来检验从一个方向的光面获得真局域性的尝试，见[同轴实交](parallel.md)。

## 可保留的算子

用 $n,d$ 两个未来零向量，$n\cdot d=1$，$e$ 为垂直的单位空间向量。记 $x=vn+ud+ye,\ p=an+bd+ke$，故 $2ab=M^2+k^2$。$W=\{u<0<v\}$，$\mathcal N$ 为其代数。$U$ 是物理表示，$\alpha$ 是共轭作用。令 $\mathcal H^\omega$ 为沿正整数 $N\to\infty$ 的任一自由 Hilbert 超积。存在等距
$$
 \boxed{\begin{aligned}
 J:\mathcal H\otimes\mathcal H&\longrightarrow\mathcal H^\omega,\\
       J(A\Omega\otimes B\Omega)&=[\,\alpha_{Nn}(A)B\Omega\,],
                        && A\in\mathcal N,\ B\in\mathcal N'.
 \end{aligned}}                                                       \tag{1}
$$
像空间上，物理平移、保持 $n$ 的零旋转、所有允许的实剖面酉 $e^{itH_g}$ 都是两个原表示的张量积。这里 $H_g=b\int g(Y+x)\mu(dx)$，$Y=i\partial_k$，特别有 $Q=H_{y^2}=b(Y^2+\Lambda^2)$。两个翻号的积对应总翻号。只对本节所列群元断言交织，特别没有把改变 $n$ 的推进列入。

证明。非真空的 $b$ 谱绝对连续，所以
$U(Nn)\to|\Omega\rangle\langle\Omega|$ 弱收敛。$\alpha_{Nn}(\mathcal N)\subset\mathcal N$ 给
$$
 \langle \alpha_{Nn}(A)B\Omega,\alpha_{Nn}(C)D\Omega\rangle
   =\langle\Omega,\alpha_{Nn}(A^*C)B^*D\Omega\rangle
   \longrightarrow
      \langle A\Omega,C\Omega\rangle\langle B\Omega,D\Omega\rangle .
$$
两楔循环给 (1)。先在两枚固定、分别严格内含于 $W,W'$ 的小菱形中取 $A,B$。小平移或小的保持 $n$ 的零旋转与 $U(Nn)$ 交换，且不破坏两侧定位。两枚小菱形已经各自循环，故这些小群元在全张量积上交织。取乘积后参数不再受限。

取 $g\ge0,t>0$，记 $V=e^{itH_g}$、$C_t=VCV^*,D_t=VDV^*$。由剖面包含 $C_t\in\mathcal N$，由 $b$ 对易有
$$
 \begin{aligned}
 \langle \alpha_{Nn}(A)B\Omega,V\alpha_{Nn}(C)D\Omega\rangle
   &=\langle\Omega,\alpha_{Nn}(A^*C_t) B^* D_t\Omega\rangle\\
   &\longrightarrow
       \langle A\Omega,V C\Omega\rangle\langle B\Omega,V D\Omega\rangle .
 \end{aligned}                                                       \tag{2}
$$
只把 $B^*$ 交换过去。$D_t$ 无须留在左楔。极限压缩为酉，故是交织。取伴随及分解 $g=g_+-g_-$ 后得全部实剖面。

为避免超积中不连续表示的谱演算歧义，(1)–(2) 中的矩阵元是普通序列极限。先对有限张量和、在内积两侧都取 (1) 的代表，结论由聚类给出。平移和零旋转的任一固定参数可用温和的小步乘积逼近，每步在稠密核上按普通范数误差估计传递。等价地，对每个自由超滤子都有同一个等式，故普通极限成立。这样对任意有限个强对易的所列生成元，其指数的联合矩阵元在普通意义收敛，极限在原点连续。由特征函数收敛得到有界连续联合演算，允许在极限测度零集上有间断。向量交织再由同一函数的模平方得到。不同组的乘积按次序交织。

## 自旋的线性增长

取 Pauli–Lubanski 标量 $W_P$，正质量上为 $MS$，$S$ 是适配标架的静止自旋。选符号使 $\det(n,p_1,p_2)=b_1 k_2-b_2 k_1$。在 (1) 中有
$$
  \boxed{\qquad (W_P/N)_{\rm lim}
               =D_{12}:=\det(n,p_1,p_2)=b_1 k_2-b_2 k_1 .\qquad}       \tag{3}
$$
含义为对每个 $f\in C_0(\mathbb R)$，$[f(W_P/N)]J=J f(D_{12})$。特别在两腿都无真空时，对任一固定 $L$，
$$
          [\mathbf1_{|MS|\le L}]J=0                                  \tag{4}
$$
于此部分。由外变量 $dk_1dk_2$，$D_{12}=0$ 是零测集。

证明。在两小菱形内取经 Poincaré 群紧窗磨光的有界元，使各固定阶导数有界，仍各自循环。写 $A_N=\alpha_{Nn}(A)$。平移生成元在 $A_N B\Omega$ 上按两项分配，Lorentz 生成元另有第一腿轨道项。具体用
$$
 \alpha_{\exp(sL)}(A_N)=
   \alpha_{Nn}\!\left(\alpha_{N(\exp(sL)n-n)}
                              \big(\alpha_{\exp(sL)}(A)\big)\right)
$$
在零处求导。除以 $N$ 后，唯一常数项是在第一腿乘 $p_1\cdot L n$。再按 $W_P=\pm\frac12\epsilon_{\mu\nu\rho}P^\mu L^{\nu\rho}$ 收缩，$P$ 是两腿之和，第一腿与自身的反对称积为零。故
$$
           [(W_P/N) A_N B\Omega]=
                      J D_{12}(A\Omega\otimes B\Omega).
$$
其余项在普通范数为 $O_{A,B}(N^{-1})$，只含固定阶有界导数。这里生成元均按自伴规范取，整体方向由 (3) 决定。上述向量张成 $D_{12}$ 的图核。确实先在两腿各截能量，再用小菱形循环逼近各腿，最后各施固定紧支光滑时间近似单位使逼近提升至能量图，仍可事先留出菱形余量。对 $(W_P/N\pm i)^{-1}$ 在 $(D_{12}\pm i)$ 作用于图核的像上取极限，即得 (3)。连续上盖缩至零点给 (4)。

## 内部的两份质量和一根横轴

两腿都去真空。令
$$
 b=b_1+b_2,\quad \tau=b_1/b,\quad k=k_1+k_2,\quad
 r=\frac{k_1-\tau k}{\sqrt{\tau(1-\tau)}},\qquad Z=i\partial_r .
$$
联合测度按外部 $db\,dk/b$、内部 $d\tau/\sqrt{\tau(1-\tau)}$ 与 $dr$ 分解。则 (1) 给出的内部作用为
$$
 \boxed{\begin{aligned}
      M_{12}^2&=M_1^2/\tau+M_2^2/(1-\tau)+r^2,\\
      \kappa_{12}&=\tau\Lambda_1^2+(1-\tau)\Lambda_2^2+Z^2 .
 \end{aligned}}                                                       \tag{5}
$$
前式来自总动量，后式由 $Q_1+Q_2$ 除 $b$ 再减 $Y^2$。质心 $Y=i\partial_k$ 满足 $bY=b_1Y_1+b_2Y_2$，它由保持 $n$ 的零旋转给出，和 $b,Q$ 强对易。各式先截 $b$ 到正紧带后用上述联合演算。故质量和长度的有界连续函数可任意按次序相乘。这个乘法保留了 $M_i$ 与 $\Lambda_i$ 间的不对易性。在两个内部空间上，还能读得总概率
$$
 \mu_{12}=
    \tau\,(\mathrm{shift}_{\sqrt{(1-\tau)/\tau}\,Z})_*\mu_1+
    (1-\tau)\,(\mathrm{shift}_{-\sqrt{\tau/(1-\tau)}\,Z})_*\mu_2 .      \tag{6}
$$
这里 $\mathrm{shift}_t(x)=x+t$。对 $g$ 取正弦与余弦，按 (2) 先复原含质心的特征函数，再除去共同质心相位，给 (6)。

若 $F$ 是由 $M,\kappa,\mu$ 的有界连续演算组成的有限和积，输出翻号 $\sigma=\sigma_1\sigma_2$，则内部本质范数满足
$$
 \boxed{\qquad
        \|F\|_{\mathrm{ess},\sigma}
                \ \ge\ \|F_{12}\|_{\sigma_1,\sigma_2}.
           \qquad}                                                    \tag{7}
$$
确实任何固定内部紧算子 $K$ 乘 $\mathbf1_{|MS|>L}$ 的范数随 $L\to\infty$ 消失。即使外部还有恒等张量，(4) 仍说明 $[1\otimes K]J=0$ 于两腿都无真空的部分。对 $F-K$ 取下确界即得 (7)。右端含 $0<\tau<1$ 的本质上确界。乘子取有限组时，连续性也允许测试任意固定内点。

[frame]: ../../20261211-ising-c4-07-radial-comparison/commutator/frame.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[null]: ../../20261211-ising-kac-fold/modular/null.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
