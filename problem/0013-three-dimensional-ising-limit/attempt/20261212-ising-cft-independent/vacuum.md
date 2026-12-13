# 齐次温变场是局部温度演化的基态

采用[有限传播 (1)](causal.md)、[局部正规性 (1)](normal.md)、[平面传递 (2)](transfer.md)、[升温侧 (2)](hot.md)与[降温选相 (1)](selection.md)及其[局部边界版](boundary.md)和全部候选输入。取同一欧氏不变临界磁切线 $X$。在原临界磁网的局部代数并的范数闭包 $\mathfrak A$ 上，取常值剖面 $b=\kappa\in\mathbb R$ 的自同构 $\alpha^\kappa$。格上的逆温始终为
$$
                   \beta_R(\kappa)=\beta_c+\kappa\lambda_R/(3R^3).
$$
$\kappa<0$ 为升温，$\kappa>0$ 为降温。以 $\mu_\kappa$ 为该模型无限体积**自由态**的同列磁极限。降温时为两支等权混合。

**结论**。存在 $\mathfrak A$ 上局部正规的 $\alpha^\kappa$ 基态 $\omega_\kappa$。写其 GNS 表示为 $(\mathcal H_\kappa,\pi_\kappa,\Omega_\kappa)$，实现时间演化的幺正群为 $e^{isD_\kappa}$，则 $D_\kappa\ge0$、$D_\kappa\Omega_\kappa=0$。对任意时间零的局部有界连续磁窗柱函数 $B_j$，有
$$
 \boxed{\quad
   E_{\mu_\kappa}\prod_{j=0}^k B_j(X_{v_j})=
     \langle\Omega_\kappa,\pi_\kappa(B_0)e^{-(v_1-v_0)D_\kappa}
              \cdots e^{-(v_k-v_{k-1})D_\kappa}
                         \pi_\kappa(B_k)\Omega_\kappa\rangle,
                 \qquad v_0\le\cdots\le v_k .
            \quad}
 \tag{1}
$$
左边包括存在平面磁迹的结论，沿时间平均恢复全部体磁矩和原场律。这把由临界磁场构造的温度演化同真实均匀温变模型相接。没有预设不同温度的无限体积表示全局等价。

## 先把格上的极限和热带极限对齐

对 $L,T>0$，取 $b_L=\kappa\mathbf1_{[-L,L]^2}$，令 $K=K_{b_L}$。把温变保持在整个观测时间段内并向两端各延长 $T$。由[平面传递 (2)](transfer.md)，该真实温变的平面特征函数是
$$
    \frac{
     \langle\Omega,K(T) B_0 K(v_1-v_0)\cdots
                              K(v_k-v_{k-1}) B_k K(T)\Omega\rangle}
     {\langle\Omega,K(2T+v_k-v_0)\Omega\rangle}.
 \tag{2}
$$
这里每个 $B_j$ 是有限枚 $B(f)=\exp(iX_0(f))$ 的线性组合，可先用特征函数再扩充。为确保盒内部**所有键**与齐次模型相同，按该稿格上三个方向均分的实现，末端平面横键的半权只影响最外一格。

在格上令 $R\to\infty$ 再让 $L,T\to\infty$，(2) 的极限与一开始取齐次格模型相同。升温侧以正负外壁单调耦合，用[远壁估计 (3)](hot.md)，在一枚物理平面上权 $u_R/R^2$，一阶误差仍为 $O_{B_j}(\min(L,T)^{-\alpha})$。降温侧整体翻号对称，只需看偶部，直接用[边界比较 (1)](boundary.md)的任意铁磁外图版，两模型都可以和同一个内自由盒相比。均匀的各阶平面矩上盖由[传递稿末节](transfer.md#带平面读数的配分)给出。故全格平面窗的特征函数及混合矩在原列有极限，允许格层时间收敛到任意固定组。这种近似在时间紧集上一致，故极限二次均方连续，沿法向薄带平均有相同极限。用紧时间区间的 Riemann 和逐矩传递，格上的体窗本来就是该层和，因此这些迹正是 $\mu_\kappa$ 的平面迹，可在其原概率空间用薄带极限实现。以上双极限同样允许先固定 $L$ 使 $T\to\infty$ 再送 $L$，只要所取极限存在。

特别在单张有界平面片上，$\mu_\kappa$ 的迹律与临界迹律 $\pi$ 在该片的限制**相互绝对连续**。取固定覆盖这枚片且有正缓冲的对称热带为参考，按[局部赔率](local.md)将片分割成固定枚小块，均匀温度和参考温度在其共同缓冲内一致。给定任意两种外部自旋，片边际密度比有固定正上下界。先在格上比较再用有界连续柱函数传递。参考带的平面密度是归一后的 $|K_{b_L}(T)\Omega|^2$，由 (2)。该函数几乎处处严格正，因为半群保持非负且无核。若在正测度集 $A$ 上为零，则 $K_{b_L}(T)\mathbf1_A$ 为非负且与一正交，故为零，矛盾。此处非负性来自[截断 (5)](cutoff.md)的强极限。相同的密度比较对真实正负相分别成立，因格上允许任意外部符号。平面矩与极限可另由[两支辨识](ordered.md)得到。该局部结论与整个三维场律可能互奇异相容。

## 有限空间截断的低能向量

暂时固定 $L$，令 $e_L=\inf\operatorname{spec}H_{b_L}$、$A_L=H_{b_L}-e_L$，
$$
           \psi_{L,T}=K_{b_L}(T)\Omega/\|K_{b_L}(T)\Omega\|.
$$
$\Omega$ 的 $A_L$ 谱测度支撑下端为零。否则若其有正隙，因 $K$ 保持正性，一切有界平面向量的谱对角均可用上确界平方乘真空对角上盖，稠密性迫使 $\inf\operatorname{spec} A_L>0$。故 $\psi_{L,T}$ 的能谱随 $T\to\infty$ 集中于零，可在固定紧时间段上得到下式。
$$
         \|(e^{is A_L}-1)\psi_{L,T}\|+
              \|(e^{-v A_L}-1)\psi_{L,T}\|\to0,\qquad v\ge0 .
 \tag{3}
$$
不需空间截断生成元已有基态本征向量。

取 $L_j\to\infty$，选择 $T_j\ge j$ 使 (3) 对 $|s|,v\le j$ 小于 $1/j$。相应向量态在 $\mathfrak A$ 上可再取子列得逐点收敛的 $\omega_\kappa$。具体地，[正规性 (1)](normal.md)使每个整数半径的限制的弱星闭包仍由正规态组成。在可分 $\mathcal H$ 上，正规态由单位球中可数强星稠密集分开，故此紧闭包可度量。逐半径取对角列，再用共同范数一。此处选取的是临界局部网的态，不改变实际格距序列的磁场极限。

## 正能与实时间

对任意有限组固定局部算子及时刻，由[空间截断无关性 (1)](causal.md)，充分大 $j$ 时所有 $\alpha^\kappa_s$ 可用 $e^{is A_{L_j}}$ 实现。结合 (3)，得到 $\omega_\kappa$ 不变。GNS 的实现群强连续，因为固定局部 $F$ 的有限时间轨道用同一紧支剖面幺正实现，落在同一略大局部代数，且 $\omega_\kappa$ 在该代数上正规。稠密性处理一般 $F$。对局部 $F$，
$$
  \omega_\kappa(F^*\alpha^\kappa_s(F))
       =\lim_j\langle F\psi_{L_j,T_j},
                          e^{is A_{L_j}} F\psi_{L_j,T_j}\rangle .
$$
右端为非负频谱的点态极限。各项一致有界，故 Fourier 支撑在分布极限保留。得 $D_\kappa\ge0$。

取实数 $s_1,\ldots,s_k$。同理得
$$
 \langle\Omega_\kappa,\pi_\kappa(B_0)e^{is_1D_\kappa}
       \cdots e^{is_kD_\kappa}\pi_\kappa(B_k)\Omega_\kappa\rangle
  =\lim_j\langle\psi_{L_j,T_j},B_0 e^{is_1 A_{L_j}}
               \cdots e^{is_k A_{L_j}} B_k\psi_{L_j,T_j}\rangle .
$$
将平移依次移至右端，最后误差由 (3)，所以这是普通实时间的收敛。按各个 $s_i$ 独立积分 Poisson 权 $v/(\pi(s_i^2+v^2))$，其 Fourier 变换为 $e^{-v|p|}$，在非负谱上就是欧氏半群。各因子有统一范数上盖，交换有限重积分和极限合法。取 $v=v_i-v_{i-1}$，零间隙直接合并。右边改写为 (2) 时还须除以 $\langle\psi_{L_j,T_j},e^{-(v_k-v_0)A_{L_j}}\psi_{L_j,T_j}\rangle$，这项由 (3) 趋于一。得 (1)。

反过来，这些实时间磁乘积矩由 (1) 唯一确定。正能谱给每个间隙的上半平面有界全纯延拓，虚轴正半线的值决定其余值和实轴连续边界。故 $\pi_\kappa(\alpha^\kappa_s(B(f)))$ 生成的磁循环子空间中的实时间场表示不依赖上述取态选择。正时间磁乘积的 OS 像与这子空间等距，因内积正是 (1)。这些像在其中稠密，可对消去它们的向量逐间隙解析延拓回实时间，再用不变性。此处未断言全 $\mathfrak A$ 上的延拓态唯一，亦未给出瞬时磁乘法以外的任意局部算子都可由变温磁场生成。
