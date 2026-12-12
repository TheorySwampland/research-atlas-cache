# 相邻真圆盘的总角零分量

采用[球对称极值源 (1)–(3)](shell.md)、t16x [总角零的适配标架](../../../20261211-ising-kac-fold/mellin/ball.md#横变换的输入)、t16y [质量余弦传播](../../../20261211-scale-rigidity/sphere/rest.md)、03 [内部短带的强紧性 (2)](../../../20261211-ising-c4-03-even-channel/wing/internal.md)及各自输入。$\mathcal J=MS$。不要求 $\Lambda$ 和 $\mathcal J$ 对易。以下 $\Lambda$ 的输出窗作用在全内部空间。对 $R\ge1$ 写
$$
 \begin{aligned}
     \mathscr R_{X,R}
       &=\{\xi\in V_{2R}\cap(V_R)^{\perp_{\mathbb R}}:
                    \xi\text{ 翻号奇且普通空间旋转不变}\},\\
     \mathcal D_X \xi&=
       \phi(M)\int\overline{z(b,k)}\,\xi(b,k)\,\frac{db\,dk}{b}.
 \end{aligned}
$$
这里 $V_R$ 取真实圆盘的实空间。固定任意非负非零 $z\in C_c^\infty((0,\infty)\times\mathbb R)$，$\phi$ 光滑实偶、紧支、在零附近取一。也可取复 $z$，只要 $c_z=\int\overline z e^{-E_0}\,db\,dk/b\ne0$，$E_0=b+k^2/(4b)$。两项均可事先固定。把 $\mathcal D_X$ 看成从物理空间到全内部空间的有界算子。

## 所需的一个指数

置
$$
      B(R)=\sup_{X\in\mathcal F}
         \sup_{\xi\in\mathscr R_{X,R},\,\|\xi\|\le1}
                     \|\mathbf1_{\Lambda\le1}\mathcal D_X\xi\| .
$$
则
$$
  \boxed{\qquad
       \sum_{j\ge0} 2^{j\delta_+} B(2^j)<\infty
           \quad\Longrightarrow\quad
        \sup_{X\in\mathcal F,\ 0<t\le1}
         \frac{\|e^{-\Lambda^2/2}P_X(t)\|}{m_X(t)}<\infty .
       \qquad}                                                      \tag{1}
$$
特别若 $B(R)\le C_\epsilon R^{-1/4+\epsilon}$ 对充分小的一个固定 $\epsilon>0$ 成立，便可接[单磁极值的全一排除](peak.md#与全一假设的关系)。以下把困难缩至一组已具有任意阶 $\mathcal J$ 上盖的向量。没有证明 (1) 的左件。

若右件失败，取[球对称稿](shell.md)的 $F_i$。由极值列的低质量支撑，
$$
    \mathcal D_{X_i}F_i=c_z w_i+O(t_i^2/\lambda_i),\qquad
       \liminf_i\|\mathbf1_{\Lambda\le1}w_i\|^2\ge1-\delta_+ .
$$
第二式由[极值列 (4)](peak.md#双侧纪录和全部输入)先对 $u_i$ 用 Chebyshev，再用 $\|\mathbf1_{\Lambda\le1}w_i\|\ge\|\mathbf1_{\Lambda\le1}u_i\|$。因此 (1) 左端的求和条件与下式矛盾，
$$
   F_i=E_1 F_i+\sum_{j\ge0}(E_{2^{j+1}}-E_{2^j})F_i .
$$
确实各差项在 $\mathscr R_{X_i,2^j}$ 中，旋转和翻号保持两个实空间。其范数按[球对称稿 (1)](shell.md#结论)至多为 $C 2^{j\delta_+}$，且每个固定 $j$ 时趋零。应用 $\mathbf1_{\Lambda\le1}\mathcal D_{X_i}$ 后用级数支配收敛，首项也趋零。

解释各 $i$ 的级数恒等式。若一个奇向量与所有 $V_R$ 实正交，它对任一局域自伴元的真空腿的所有实时间平移也如此，因每个固定平移落在某个更大圆盘空间。配对的实部恒零，而 Fourier 测度支在能量正半轴上，且奇扇区无零能原子。因此整个配对为零。由[真磁场网循环性](../../../20261211-ising-kac-fold/modular/energy.md)得该奇向量为零。实正交投影的递增强极限给恒等式。

## 两个高端上盖

对 $\xi\in\mathscr R_{X,R}$ 的单位球，$v=\mathcal D_X\xi$ 对每个整数 $N\ge1$ 都有
$$
   \boxed{\qquad
      \|(1+|\mathcal J|)^N v\|+\|(1+\Lambda/R)^N v\|
                         \le C_{N,z,\phi}.
      \qquad}                                                       \tag{2}
$$
第一项只用总角零，第二项只用 $\xi\in V_{2R}$。特别，对任意固定 $q>0$，
$$
 \left|\ \|\mathbf1_{\Lambda\le1}v\|-
      \|\mathbf1_{\Lambda\le1}\mathbf1_{|\mathcal J|\le R^q}v\|\ \right|
                    \le C_{q,L}R^{-L}\qquad(L>0).                  \tag{3}
$$
这里高自旋乘积可去掉，不能再把剩余两道窗换成两个低谱空间的交。

### 总角零

先按质量、静止自旋 $j$ 分解。写 $p=(E^2-M^2)^{1/2}$，$p_x=p\cos\varphi,\ k=p\sin\varphi,\ 2b=E-p\cos\varphi$，$db\,dk/b=dE\,d\varphi$。总角零在无旋转标架写作 $e^{ij\varphi}f_j(E)$，在这里的标架写作
$$
     (-1)^j f_j(E)\left(
          \frac{p-E\cos\varphi-i\operatorname{sgn}(j)M\sin\varphi}
               {E-p\cos\varphi}
                        \right)^{|j|}.
$$
$j=0$ 取幂为一。此式只用两标架之间的几何换元，由[总角零标架公式](../../../20261211-ising-kac-fold/mellin/ball.md#横变换的输入)中 $P_j/p$ 的代入给出。无须 $f_j$ 延拓为整函数。$p=0$ 是零测集。括号为模一标量，$j\ne0$ 时其辐角对 $\varphi$ 的导数为 $\operatorname{sgn}(j) M/(E-p\cos\varphi)$。因 $\phi(M)$ 和 $z$ 的支撑，$E$ 有共同上界。故用相位分部 $N$ 次，角积分余下的标量系数至多
$$
                       C_N(1+M|j|)^{-N}.
$$
这里相位导数的倒数只付 $(E-p\cos\varphi)/(M|j|)$，固定阶角导数有相同上盖。$M|j|\le1$ 时用普通有界性。其后按 $E$ 用 Cauchy，再在全部重数求平方和，得 (2) 第一项。正质量采用 07 [零壳排除](../../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。

### 真实圆盘

取 $L\ge C_{z,\phi}R$，$h$ 为支在 $\Lambda\ge L$ 的任意内部单位向量。用[球对称稿 (2)](shell.md#实楔的负推进谱)取半径 $2R$，需配对的另一槽是
$$
         Z=\tau_{2R}(z\,\phi(M)h)
             =z(b,k)e^{4iR(b-k^2/(4b))}
                       e^{-iR M^2/b}\phi(M)h .
$$
其 $B^m$ 图范数至多 $C_m R^m$。$Z$ 在 $\Lambda<L/2$ 的部分普通范数至多 $C_m L^{-m}$。确实对每个所用的 $b$，$e^{-iR M^2/b}\phi(M)$ 是偶质量窗，其 Fourier 变换只在 $|s|\ge L/2$ 才可能贡献，因[余弦传播速度一](../../../20261211-scale-rigidity/sphere/rest.md)。在该段相位 $\pm sM-RM^2/b$ 于 $\phi$ 的支撑上一阶导数模至少为 $|s|/2$，增大 $C_{z,\phi}$ 即可。反复分部给任意 $m$ 的一次积分上盖 $C_m L^{-m}$，对 $b$ 一致。

余下的 $Z$ 用 (2) 的实楔估计，因 $b$ 在固定正紧段，只需有限二幂带，每带费用至多 $C_m(R/L)^{2m}$，并且 $\Lambda$ 截断与 $B$ 对易。由对偶得
$$
                    \|\mathbf1_{\Lambda\ge L}v\|\le C_m(R/L)^m .
$$
对 $L/R$ 的二幂段求和给 (2) 第二项。

## 强紧性没有给出的幂

固定 $R$ 时，(2) 和 $\phi$ 的质量紧支撑满足 03 [内部稿 (2)](../../../20261211-ising-c4-03-even-channel/wing/internal.md#结论)，故此时 $v$ 跨切线强预紧。若 (1) 右件失败，任取 $q>\delta_+$，沿一列 $R\to\infty$ 有 $R^q B(R)$ 无界，且可在 (3) 的任一小正幂门槛下见到。此时 $v$ **在乘长度窗以前**有共同的任意阶自旋乘积矩，之后的矩未受 (2) 控制。而未乘长度窗的上盖只有 $\Lambda/R$。还缺 $\xi$ 和 $V_R$ 实正交给出的小长度损失。
