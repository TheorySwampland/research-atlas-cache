# 原格标记桥的面磁频带

ising-03，Lacia。用[位置轨道](path.md)、[原格质量梯度](weight.md)、05 端[二阶振幅 (4)–(6)](../../20261211-ising-c4-05/second.md)及各自候选输入。以下只在单个原格上做一致估计。用 $\mathsf T$ 表物理传递，$T$ 仍表桥时长。$g_r^2$ 为轴距 $r$ 的二点，沿用[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的 $g_r/g_R\lesssim(R/r)^\beta$，$1/2<\beta<3/4$。所有位置尺度取整，比较常数不依赖取整。

## 读面记录的版本

原格面磁窗和边上的读法为
\[
       X_R(\eta)=\frac1{R^2 g_R}\sum_i \phi(i/R)\eta_i,
           \qquad \widetilde F(i,\eta_{\ne i})=F(\eta^{i,+}).
\]
$\phi$ 实，$|\phi|\le1$，支在固定紧片，不要求有一致连续模。在[位置轨道](path.md)的原格桥上记边状态为 $e_t$。下文只对充分大 $R$ 使用，分母 $Z_R$ 一致有正下界。固定 $R$，可使标签及填正后的完整面记录在离散标签和可数积拓扑中右连续有左极限。确实对任意有限站集合，把[边生成元](edge.md)中的换站及该有限集合中未标记站的翻动取作有界非对角正扰动。余下半群保正，保持位置和这些站的读法。由[桥稿中原格路径的级数](path.md#原格路径与一个双向估计)，这部分扰动的次数几乎必然有限，在确定时刻无跳。取可数多个有限集合，用有理时刻及端点的共同分布作右连续延拓即可。固定尺度的 $\mathsf T^n X_R$ 连续，因为给定底面，远壁对固定内区的影响一致趋零，按[实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)。所以所用的这些标量读数也有同一版本。

对 $1\le r\le R$，记 $a=r/R$。考虑
\[
       F_r=(\mathsf T^{2r}-\mathsf T^{4r})X_R,\qquad
       F_{\rm low}=\mathsf T^{2r}X_R,\qquad
       F_{\rm raw}=(I-\mathsf T^2)X_R .
\]
$F_{\rm raw}$ 一律取 $r=1$。对每个 $0<\gamma<1-\beta$ 及任意固定 $N<\infty$，
\[
 \boxed{\quad
 \Pr_R\left(\sup_{0\le t\le T}
              |\widetilde F(e_t)|>a^\gamma\right)\le C_{\gamma,N}a^N
      \qquad(F=F_r,F_{\rm raw}) .
 \quad} \tag{1}
\]
由标准清洁盒磁化上盖，$\|\mathsf T^{2r} X_R\|_\infty\lesssim g_r/g_R\lesssim a^{-\beta}$，原始读数在 $r=1$ 也有该盖。因此 (1) 给出所有有限 $q\ge1$ 下
\[
 \left\|\sup_{t\le T}
 \left|\widetilde X_R(e_t)-\widetilde{\mathsf T^{2r} X_R}(e_t)\right|
     \right\|_{L^q(\Pr_R)}
      \lesssim_{\gamma,q} a^\gamma,\qquad r\text{ 为二幂}.
 \tag{2}
\]
确实从 $F_{\rm raw}$ 及所有二幂 $l<r$ 的 $F_l$ 望远镜求和，异常集上用确定上盖，再选足够大 $N$。取最大的不超过 $R$ 的二幂，也得到原始读数在全时段上确界的一致所有有限矩。

## 原面下的尾

先不作标记。设给定一张中间面，读离面 $r$ 处的同一磁窗。所读窗减去条件均值后有一致次高斯上盖，方差参数可取 $C a^{2-2\beta}$。事实上任意附加实场下，截断二点在零和删去中间面后的自由半空间二点之间，用[实场协方差比较](../../20261211-tangent-uniqueness/fk/trace.md)的同一有限图输入。水平距离 $d$ 在 $O(r)$ 内用全格 $C g_{1\vee d}^2$。$d\gg r$ 时每端至半宽 $c d$ 壁的预测振幅至多 $C g_r(r/d)^p$，由清洁盒及[严格壁臂](../../20261211-conformal-locality/surface/arm.md)，$p>1$。给两壁后条件独立，故自由二点至多 $C g_r^2(r/d)^{2p}$。于是水平行和至多 $C r^2g_r^2$，对任意附加实场下的对数矩母函数取二阶导数，用绝对窗值，得
\[
          C\frac{R^2 r^2g_r^2}{R^4g_R^2}\lesssim a^{2-2\beta}.
\]
固定中间面后，上下相距此面 $r$ 的两张面独立同律。把两窗之差向第一张面投影便是 $(I-\mathsf T^{2r})X_R$。条件 Jensen 及再作用 $\mathsf T^{2r}$ 的保概率性给出
\[
       \pi(|F|>c a^\gamma)\le C_{c,\gamma,N}a^N
       \quad (F=F_r,F_{\rm raw})
 \tag{3}
\]
对任意固定 $c>0$。这里只用热浴前的真面律 $\pi$，尚未把它代替桥的边际。

## 逐站和梯度平方

设 $v=\sqrt{s_R}D u$，$\|u\|_\infty+\|s_R L u\|_2\le C$，记
$d\nu_v=(\sum_i m_i |v_i|^2)d\pi$，$s_R=c_*R/2$ 如[热浴标定](heat.md)。对以上三种 $F$，可以取共同的逐站上盖 $b_j(\eta)\ge0$，允许依赖紧片和 $r,R$，不依赖 $\phi$。写 $A=s_R\sum_j b_j^2$。则
\[
 \boxed{\begin{aligned}
     |D_j F|&\le b_j,\qquad
       \sup_j\|b_j\|_\infty\lesssim a^{2-\beta}r^{-p},\\
     \|A\|_{L^q(\pi)}+\|A\|_{L^q(\nu_v)}
       &\le C_q a^{1-2\beta-1/q},\qquad 1\le q<\infty .
 \end{aligned}} \tag{4}
\]
一次或两次翻站只改变 $b_j$ 的固定倍数。固定 $R,r$ 时还可使 $\sum_j\|b_j\|_\infty^2<\infty$。

将原格上水平支撑按边长 $r$ 分成 $O(a^{-2})$ 片 $Q$。设 $\ell_{Qj}$ 为 $r+\operatorname{dist}(j,Q)$ 向下取到 $2^nr$ 档。按[二阶振幅 (4)–(5)](../../20261211-ising-c4-05/second.md)，磁窗预测中片 $Q$ 的贡献的半差至多
\[
       C a^{2-\beta}
             (r/\ell_{Qj})^p\alpha_j(\ell_{Qj}) .
\]
这里 $\alpha_j$ 用[原格质量梯度 (2)](weight.md)的记号，半宽改变固定倍不影响。取这些量的和作 $b_j$，在 $r=1$ 另加原始读数的逐站上盖 $C R^{-2}/g_R$ 乘支撑指示。改站比较由[两端改场](../../20261211-ising-c4-05/evolution/hessian.md#两端改场)给出。因 $\alpha_j(\ell)\lesssim \ell^{-p}$ 且 $2p>2$，按距离求和得首行和固定 $R,r$ 的平方可和性。

取 $2<\zeta<2p$，对每个 $j$ 有 $\sum_Q(r/\ell_{Qj})^\zeta\le C$。加权 Cauchy 给
\[
   A\le C R a^{4-2\beta}
       \sum_Q\sum_{\ell=2^nr,\ n\ge0}
            (r/\ell)^{2p-\zeta}\frac{Z_{\ell,Q^+_\ell}}{\ell}
       + C {\bf1}_{r=1}R^{2\beta-1} .
\]
$Q^+_\ell$ 为以 $Q$ 为心、边长固定大倍 $\ell$ 的片，$Z$ 按质量梯度稿 (1) 定义。由该稿 (1)、(6)，其两种 $q$ 次范数至多 $C_q(1+R/\ell)^{1/q}$。求和即得 (4)。这里保留了远端的 $(r/\ell)^p$，对全部片直接作无权 Cauchy 会丢去两个尺度幂。

设 $j_R(e,de')$ 为乘过 $s_R$ 的完整无势非对角跳率，包含普通翻动和换站。用 (4) 可取不依赖窗的对称上盖 $G_*(e,e')\ge|\widetilde F(e')-\widetilde F(e)|$，使
\[
  \|G_*\|_\infty\lesssim a^{2-\beta}r^{-p},\qquad
   \int G_*(e,e')^2j_R(e,de')\le C A(\eta),
  \quad e=(i,\eta_{\ne i}).
 \tag{5}
\]
对普通翻动 $j$ 用 $C b_j$，换站 $i\to j$ 用 $C(b_i+b_j)$，可在两份填正记录取较大值，因为填正后的记录相差至多两站。用[边生成元 (3)](edge.md)的普通翻率上盖及未加速换站行和上盖即得。任意代表 $\eta$ 都可用。

## 把尾传到桥上

令 $F=F_r$ 或 $F_{\rm raw}$。固定 $c>0$，有
\[
      \nu_v(|F|>c a^\gamma)\lesssim_{c,\gamma,N}a^N .
 \tag{6}
\]
只需 $a$ 充分小。取光滑截断 $h$ 在 $|F|\le c a^\gamma/2$ 时为零，在 $|F|\ge c a^\gamma$ 时为一，中间斜率至多 $C_c a^{-\gamma}$。用[质量梯度 (6) 的测试](weight.md#加在平滑后的真实热浴梯度上)，以 $h^2u$ 配 $s_R L u$，得
\[
 \int h^2\,d\nu_v\lesssim \|h^2\|_{L^2(\pi)}
                     +s_R E_\pi\sum_j |D_j h|^2 .
\]
由 (4)，第二项至多
$C_c a^{-2\gamma} E_\pi[{\bf1}_{|F|>c a^\gamma/4}A]$，固定一两站的误差为 $o(a^\gamma)$。由 (3)、(4) 得 (6)。

最后用同样的截断，阈值取 $a^\gamma/2$ 和 $a^\gamma$，作用在 $\widetilde F$ 上记作 $H(e)$。原格桥在时刻 $t$ 的向量 $w_t^R,u_t^R$ 都满足 (4) 对 $v$ 的假设。由 (6)，初值 $H(e_0)$ 非零的概率为任意高幂。采用[桥稿 (5)–(6)](path.md)，针对完整边变量的差，得
\[
 E_R\sup_{t\le T}|H(e_t)-H(e_0)|
 \le C\left(
    \int_0^T\!\!\iint w_t^R(e) u_t^R(e')
        |H(e')-H(e)|^2\,dm(e)j_R(e,de')\,dt
               \right)^{1/2}.
 \tag{7}
\]
此处 $dm$ 为原格边测度。核对推广，先在有限翻站系统，对完整边的反对称差用桥稿证明，普通翻动也进入鞅。对固定 $R$ 取有限系统的极限，左端先用有限个有理时刻的最大值，再取可数上确界。右端的平方差核有统一行列和上盖，由 (5) 及固定 $R,r$ 的确定平方可和性。有限限制删去的部分强趋零，可先在有限根数的输入上按行和与对称性作支配收敛，再用算子范数。端点可先取有限根、严格正有界近似，再用[边生成元](edge.md)的半群强收敛。故 (7) 成立，不需在无限系统上事先认定完整跳和的鞅表示。

对右侧用 $2wu\le w^2+u^2$ 及对称性。以 $v=w_t^R,u_t^R$ 分别计，(5) 给括号内的费用至多
\[
         C a^{-2\gamma}\int_0^T\!
          \sum_v\int {\bf1}_{|F|>a^\gamma/4} A\,d\nu_v\,dt.
\]
这里同样只改有限站。由 (4)、(6) 是任意高幂，结合初值即得 (1)。本页没有把原始面磁窗直接放入连续标记闭型的有限能量域。
