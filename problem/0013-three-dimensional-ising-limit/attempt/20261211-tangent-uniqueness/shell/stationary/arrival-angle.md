# 零点的全部磁导数与相邻角的延迟

Lacia，t16v。固定题定模型的任一实际切线。采用[零频率 (1)–(5)](arrival-zero.md)、[反向读数 (1)–(6)][return]、[共同多项式族 (1)–(4)][pencil]和 02 [相邻角 (1)–(4)][angle]的候选输入。以下始终在移动带重数空间中。内积右线性，$Q_i=A_i(0)$ 表磁输入上的两枚向量坐标，与物理光荷分开。

## 在离零平滑磁波上取全阶导数

将零频率稿的 $\mathcal I_{\rm mag}$ 按 $Q=(Q_1,Q_2)=q$ 的联合谱表示为平面函数。极径 $a=|q|=\sqrt{2M}$，角测度为概率，$M$ 的测度记 $d\nu$。把
$$
                  \mathcal D=C_c^\infty(\mathbb R^2\setminus0)
$$
的限制当成该空间的稠密核，不要求 $d\nu$ 有密度。则对每个 $v\in\mathcal D$，存在 $\mathcal V=\operatorname{Dom}\sqrt{H_0(0)}$ 中的向量 $U^{[j]}v$，使任给整数 $N\ge0$，
$$
 \boxed{\begin{aligned}
  \left\|U(z)v-\sum_{j=0}^N z^j U^{[j]}v\right\|_{\mathcal V}
                     &=O(|z|^{N+1}),\\
   \frac1{2d}\int_{-d}^d
      \left\|U(r)v-\sum_{j=0}^N r^j U^{[j]}v\right\|_{\mathcal V}^2dr
                     &=O(d^{2N+2}).
 \end{aligned}}                                                       \tag{1}
$$
第一行沿上半面每个固定非切锥。常数对每个固定紧支撑只需有限阶半范数，$U^{[0]}=U_0$。$H_\nu(0)$、$C_i(0)$、$D_i$ 等在输出侧的算子均沿用主端多项式稿。未断言在频率零有整圆盘解析性。

### 先保持能量图

对上述 $f_{s,k}=M^{2k}e^{-sM}\Phi$ 的零角输入，[零频率稿 (4)](arrival-zero.md#两边共同的-taylor-系数)可在 $\mathcal V$ 中用。确实对 $|z|\le1$ 的上半面，复参数强制逆的证明给
$$
           \|U(z)f\|_{\mathcal V}\le C\|(1+M)f\|
$$
对所有有限角行及质量紧段输入成立，常数不随所用区间与行数变化。先按所需截断计算，再按右侧范数逼近。实边也成立，用实能量公式即可。

对下半面，在实轴上 $H_0(r)$ 的平方根型和 $H_0(0)$ 的平方根型相差至多 $|r|$ 乘范数，所以
$$
        \|k_v\|_{L^2(dr;\mathcal V)}
                    \le C\|(1+E)^{1/2}v\|.
$$
用四支的谱交织，$r^2\le2E$。零频率稿截辅助平面 Gaussian 的同一证明可使上式右侧误差按 $O_{s,k}(e^{-c_s b^2})$ 支付，因此 $k_{v_{s,k}}$ 的正频尾在这个图范数仍有 Gaussian 上盖。对支在 $2\sqrt P\le b$ 的逼近向量，主端 (3) 给普通 Fourier 支撑，$\mathcal V$ 连续单射到普通空间使此支撑本身在图中不变。故有图值的下条带 (2)。两边实差只用 $G$ 支，$H_0(r)\le r^2$ 在此支上，故该差在 $\mathcal V$ 中仍为 $O(|r|^{4k+\delta_-})$。照前稿的 Cauchy 核展开与 Poisson 上盖，即在 $\mathcal V$ 中得到同一结论。

### 同时扩到所有极角和质量窗

取 $4k>N$，固定 $s>0$，用任意 $g\in\mathcal D$ 作逆 Fourier 积分于零频率稿 (5)，输入为 $f_{s,k}$。在实 $r$ 上所得等式是
$$
                 g(C(r))U(r)f_{s,k}=U(r)g(A(r))f_{s,k}.              \tag{2}
$$
在复 $z$ 上只作截断积分，先不声称 $g$ 有复延拓。此步骤不需 $D$ 保持能量图。写 $g(q)=\int\widehat g(c)e^{ic\cdot q}dc$，将 $|c|$ 截到 $|z|^{-1}$。在 $|z|\le1$ 处
$$
       \|e^{ic\cdot C(z)}U(z)f_{s,k}\|_{\mathcal V}
            \le C e^{|c||\Im z|}\|(1+M)f_{s,k}\|
$$
由 (5) 的右侧，因 $A_i(z)$ 约化质量。为在左侧作 Taylor 展开，需要 $e^{ic\cdot C(z)}$ 对已得系数的图上盖。以下先在普通范数中作 (2)，再把展开误差提升到能量图。

在普通范数中，两边的指数各有整的有界扰动展开。以 $z$ 为参数，实轴每一阶 $j$ 导数范数至多 $|c|^j$，复参数再乘 $e^{|c||\Im z|}$，用有序积分即得。输入侧在 $(1+M)$ 图中有同一上盖。故左侧的截断积分在非切锥有至 $N$ 阶的普通范数展开，余项 $O(|z|^{N+1})$。实边不需截断，余项用 (1) 的均方规格。所有系数的截尾误差由 $\widehat g$ 的快降按任意固定幂支付。右侧 $U(z)$ 后的输入可同样在 $(1+M)$ 图中展开。记其系数为 $g_j$，特别 $g_0=g(Q) f_{s,k}$。各 $g_j$ 仍为 $\mathcal D$ 输入。

说明最后一句。回到未吸收相位的角坐标，取 $j_{\rm spin}=0$，以 $m$ 标普通角行。在固定质量上，$A_+(r)$ 沿 $m\mapsto m-1$ 有系数 $r-ia$ 或 $r+ia$，分别在 $|m|$ 增大、减小时使用。令 $\gamma_a(r)=(a+ir)/\sqrt{a^2+r^2}$。故 $A_i(r)$ 由 $Q_i$ 乘 $\sqrt{a^2+r^2}/a$ 后再用各行上的 $\gamma_a(r)^{|m|}$ 共轭得到。于是 $g(A(r)) f_{s,k}$ 逐行等于
$$
            \gamma_a(r)^{|m|} g_m(\sqrt{a^2+r^2}) f_{s,k}(M)
$$
其中 $g_m$ 为已按 $Q$ 选角相位的 Fourier 系数。该式实轴求导到零就给上面输入积分的各系数。任意固定阶只多付 $|m|$ 的多项式和离零倒数幂，故仍光滑紧支于同一离零环带。由于 $g_0$ 可取任意 $\mathcal D$，依次将右侧 $U(z)g_j$ 的低阶展开代入，按阶数归纳即得 (1) 的普通范数版本。对均方版本每次乘 $r^j$ 只用 $|r|\le d$。系数只依赖 $v$ 的等价类，由展开唯一性。

要提升到 $\mathcal V$，对任何 $v\in\mathcal D$ 和 $(M+c)v$ 同时用已经取得的普通范数展开。依多项式稿，固定 $c$ 足够大，在小圆盘内有全纯有界算子族
$$
    (H_0(z)+c)^{-1}:\mathcal O\to\mathcal V,\qquad
     U(z)v=(H_0(z)+c)^{-1} U(z)(M+c+z^2)v .
$$
有限角行先用原式，再按质量紧段上界放开。实边也有此式。因此在图中有 (1)，不需在 (2) 的左边单独对输出的速度求导。

## 正延迟与向量速度

在 $\mathcal D$ 上记 $G=-i U^{[1]}$，定义从 $\mathcal D$ 到 $\mathcal O$ 的算子 $\widetilde G$ 和两个对称算子
$$
      \widetilde G=G+U_0 N,\qquad
        T=U_0^*G,\qquad L=T+N,\qquad N=|m|/a .
$$
这里 $N$ 逐角行乘法。则
$$
 \boxed{\begin{gathered}
      T\ge0,\qquad
      D_i U_0 v=i(\widetilde G Q_i-C_i(0)\widetilde G)v,\qquad
      U_0^*D_iU_0=i[L,Q_i],\\
      \sum_i\|[\ L,Q_i]v\|^2+
        \sum_i\|(1-U_0U_0^*)D_iU_0v\|^2+
             \|\sqrt{1-|D|^2}\,U_0v\|^2=\|v\|^2 .
 \end{gathered}}                                                     \tag{3}
$$
若以物理原速度作比较，(3) 中所有速度仍只在移动带输出空间上使用。等式保留未被磁输入看见的两笔非负量。

由 (1) 的实边均方展开和几乎处处等距，$U_0^* U^{[1]}$ 斜对称，故 $T$ 对称。沿正虚轴用收缩得 $T\ge0$。将一次交织 $C_i(z)U(z)v=U(z)A_i(z)v$ 对 $z$ 取一次系数，使用 $\mathcal V$ 的展开，得
$$
          D_iU_0=U_0 A_i'(0)+i(G Q_i-C_i(0)G).
$$
在未吸收相位的角基中，$Q_+$ 在 $|m|$ 增大时乘 $-ia$，反向乘 $ia$。所以 $A_i'(0)=i[N,Q_i]$。代入并以 (1) 的约化作压缩即得 (3)。$Q_i L v$ 的定义由 $\widetilde G v\in\mathcal V$ 及 $\mathcal V\subset\operatorname{Dom}C_i(0)$ 获得。末行是输出二次范数的正交分解。

这里还有与高角无关的速度式。对 $c\in\mathbb R^2$，在同一核上
$$
       \left|\langle e^{ic\cdot Q}v,L e^{ic\cdot Q}v\rangle
                              -\langle v,Lv\rangle\right|
                           \le |c|\,\|v\|^2 .
                                                                    \tag{4}
$$
确实沿 $s\mapsto e^{is c\cdot Q}v$ 用 (3) 微分即可，核的有限半范数给普通强导数。$L$ 的 Friedrichs 型闭包也满足 (4)，因正型范数由 (4) 双向控制。没有假设 $L$ 在此核本质自伴。

## 在相邻角求和

把 $T$ 的第 $m$ 个对角角块记作 $T_m$。固定 $m=\ell$ 的半轴 $\ell\ge0$，或 $m=-\ell$ 的另一半轴。下文统一用下标 $\ell$，$U_{0,\ell}$ 为相应输入行的零端等距，沿半轴向外的速度记 $D_{\rm out}=D_-$ 或 $D_+$，角相位在此恢复为原多项式约定。对任意径向 $f\in C_c^\infty(0,\infty)$ 有
$$
 \boxed{\begin{aligned}
    &0\le T_{\ell+1}\le T_\ell \qquad\text{按测试型},\\
    &\sum_{\ell=0}^{k-1}\left(
        \|(D_{\rm out}U_{0,\ell}-U_{0,\ell+1})f\|^2+
          \|\sqrt{1-|D|^2}\,U_{0,\ell}f\|^2\right)
                        =2\Re\langle f,(T_0-T_k)a f\rangle .
 \end{aligned}}                                                      \tag{5}
$$
这是 02 [相邻角 (1)–(2)][angle]在实端的版本。确实 $J_\ell(iy)=I-2yT_\ell+O_f(y^2)$ 在任意两枚测试的配对下成立，由 (1) 及对称性。因此该稿 (1) 可直接取极限，相加得 (5)。或由 (3) 在相邻行间给出
$$
        U_{0,\ell+1}^* D_{\rm out} U_{0,\ell}
                         = I+T_{\ell+1} a-a T_\ell .                \tag{6}
$$
部分和有界，因为 $T_k$ 在测试上的非负型均由 $T_0$ 控制。记递减极限型为 $T_\infty$。于是 (6) 说明 $T_\infty$ 在测试上与 $a$ 交换。具体地，左端在每枚测试上趋于恒等，因 (5) 的单项趋零且 $U_{0,\ell+1}$ 等距。取极化并让 $\ell\to\infty$ 即可。由 02 的切口及[高次矩 (5)](arrival-moment.md#高角端的零点延迟)，磁列两端的这个极限型都是零。

**范围。** (3) 把真实速度的压缩写成一份有平面位置变量的交换子，$L$ 只在试域取正对称型。没有由 $N$ 的显式系数推出 $|D|=1$。在[抽象反测 (1)](arrival.md)里，角权补偿后仍可有 $L=\sqrt{-\Delta_q+c^2}$。

[return]: ../arrival/return.md
[pencil]: ../arrival/pencil.md
[inner]: ../arrival/inner.md
[angle]: ../../../20261211-ising-c4-02-entropy/border/angle.md
