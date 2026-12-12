# 真短长度带的自旋降阶与磁系数的质量正则性

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线 $X$，在增广网的正质量磁翻号奇内部空间上工作。采用 06 [短长度 (1)](../../20261211-c4-06-exterior-response/disk/short.md)、t16w [转动保持支撑 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)、[单磁余弦支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)、t16y [质量余弦传播 (2)](../../20261211-scale-rigidity/sphere/rest.md)、12 [有限静止自旋逼近 (1)](../finite.md)及各自候选输入。后半还用 [Casimir 展开](../casimir.md) 及其候选输入。沿用 06 的 $M,S,\Lambda,\Phi,h$。$M$ 与整数静止自旋 $S$ 强对易，$\mathcal J=MS$。没有假设 $S$ 的谱投影保持长度带。

## 真实交空间的 Riesz 向量

对 $r>0$ 和整数 $j\ge0$ 取
$$
 U_{r,j}=E_{\Lambda\le r}\mathcal K_{\rm odd}\cap
                   E_{|S|\le j}\mathcal K_{\rm odd}.
$$
令 $P_{r,j}$ 为正交投影。由 06 短长度稿，低质量首项 $c_X(w)$ 在这些空间的并上相容，内积右线性时
$$
 \begin{aligned}
       c_X(w)&=\lim_{a\downarrow0}
          \frac{\langle E_{M\le a}\Phi,w\rangle}
               {\|E_{M\le a}\Phi\|^2}
             =\langle z_{r,j},w\rangle \qquad(w\in U_{r,j}),\\
       z_{r,j}&\in U_{r,j},\qquad
       F_j(r)=\|z_{r,j}\|^2\le C_j^2/h(1/r)^2 .
 \end{aligned}                                                     \tag{1}
$$
这里 $j=0,1$ 用 $j=2$ 的上盖限制到子空间。大小两层嵌套时，大层向量正交投影到小层得到小层向量，故 $F_j(r)$ 对两个参数都递增。

## 逐级降阶

在 $|S|\le j$ 内，$j\ge1$，定义非负算子
$$
   A_j=M^2-\mathcal J^2/j^2=M^2(1-S^2/j^2).
$$
对 $w\in U_{r,j}\cap\operatorname{Dom}M^2$ 有
$$
 \boxed{\quad A_jw\in U_{r,j-1},\qquad c_X(A_jw)=0.\quad}           \tag{2}
$$
确实 $M^2 w$ 保支撑，取余弦的二阶差商后让长度扩大量趋零即得。$\mathcal J^2 w$ 两次用转动保持支撑，有限自旋保证每次所需的质量域。最高两行被消掉。系数为零由 (1) 的低质量极限及 $A_j\le M^2$。由正性，若 $w$ 还正交于 $U_{r,j-1}$，则只能有 $|S|=j$，特别 $c_X(w)=0$。事实上只需 $w\in\operatorname{Dom}M$ 且 $w$ 在稍小长度带 $U_{r_0,j}$ 内，$r_0<r$，便可先用支撑小于 $r-r_0$ 的实偶余弦概率窗磨光，再取与 $w$ 的配对、放回一次型。下面的有界差式还可在保有半径余量时除去质量域。

对 $0\le k<j$，在 $|S|\le j$ 定义收缩
$$
 B_{jk}=\prod_{l=k+1}^{j}(1-S^2/l^2).
$$
它在 $k<|S|\le j$ 为零，在 $|S|\le k$ 严格正。记 $B_{jj}=I$。特别 $B_{j0}=E_{S=0}$。对 $w\in U_{r,j}$、$t\in\mathbb R$ 有
$$
 \boxed{\quad
      B_{j,j-1}(1-\cos(tM))w\in U_{r+|t|,j-1},
             \qquad c_X\big(B_{j,j-1}(1-\cos(tM))w\big)=0 .
           \quad}                                                  \tag{3}
$$
在 $M$ 光滑波上把 (2) 乘余弦核积分，所需恒等式为
$\int_0^{|t|} (|t|-s)\cos(sM)A_jw\,ds=B_{j,j-1}(1-\cos(tM))w$。一般 $w$ 先以余弦小窗磨光，再以右连续的长度带取极限。由 (1) 取低质量极限仍为零。故前段所说的较小带内向量正交于大带低一阶时，对全部 $0<t<r-r_0$ 配对 (3) 得零，积分后利用 $M>0$ 得 $|S|=j$。换言之，在**半径有正余量**时，降阶的正交补确实没有磁系数。单由此不知其余部分是否有有界的分解。

## 较低自旋上测得的多项式

若 $w\in U_{r,j}$，$0\le k<j$，$R>r$，置
$$
       p_{R,k}(t)=\langle z_{R,k},B_{jk}\cos(tM)w\rangle .
$$
则
$$
 \boxed{\begin{aligned}
    p_{R,k}|_{|t|<R-r}
       &\text{ 是次数至多 }2(j-k)-2\text{ 的偶多项式},\\
    p_{R,k}(R u)&\longrightarrow c_X(w)
        \quad(R\to\infty,\ |u|<1)
                  \qquad\text{在内紧段上一致}.
 \end{aligned}}                                                     \tag{4}
$$
第一式在分布意义下把 $2(j-k)$ 阶微分移到余弦。每个内紧时间测试将 $w$ 送到 $M$ 光滑波，长度小于 $R$。对其依次用 $A_j,\ldots,A_{k+1}$，由 (2) 最终在 $U_{R,k}$ 中且系数为零。故对应导数消失。

为证第二式，固定光滑偶测试 $\psi$ 紧支于 $(-1,1)$，$\widehat\psi(m)=\int\psi(u)\cos(um)\,du$。单磁余弦支撑给 $\widehat\psi(RM)\Phi\in U_{R,0}$，系数为 $\widehat\psi(0)$。又 $B_{jk}$ 在真实零自旋为一，由 06 短长度稿 (1) 及快降有
$$
  \|\widehat\psi(RM)B_{jk}(w-c_X(w)\Phi)\|
       \le C_{\psi,j}(r/R)^\eta
                   \frac{h(1/R)}{h(1/r)}\|w\|.
$$
此式按 $M\le 1/R$ 及其后二幂带求和。在 $M>1/r$ 用普通范数与 $\|E_{M\le a}\Phi\|\asymp h(a)$ 即可，所需幂增长均由滑动幂给出。乘 $\|z_{R,k}\|$ 后得到 $p_{R,k}(Ru)$ 到常数的分布收敛。固定有限维偶多项式空间上取足够多内紧测试，即得第二式。特别
$$
               c_X(w)=\lim_{R\to\infty}\langle z_{R,0},w\rangle .
                                                                    \tag{5}
$$
右侧只用真实零自旋短带的 Riesz 向量。收敛率依赖 $j$，且 $\|z_{R,0}\|$ 可按 $1/h(1/R)$ 增长。

## 不含阶数常数的质量图

任意 $j,r$ 和 $t\ge0$，有
$$
 \boxed{\begin{aligned}
    \|(1-\cos(tM))^{1/2} z_{r,j}\|^2
        &\le 2(F_j(r+t)-F_j(r)),\\
    \int_a^{2a}\|(1+aM)^\gamma z_{r,j}\|^2\,\frac{dr}{a}
        &\le C_\gamma F_j(3a)
          \qquad(a>0,\ 0\le\gamma<1/2).
 \end{aligned}}                                                     \tag{6}
$$
确实 $\cos(tM)z_{r,j}\in U_{r+t,j}$，系数不变。因此取 $D=1-\cos(tM)$ 有
$\langle z_{r+t,j},D z_{r,j}\rangle=0$。在第一槽扣去 $z_{r+t,j}$，用 $0\le D\le2$ 和嵌套投影即得第一行。把 $0\le t\le T$ 平均，用
$1-\sin x/x\gtrsim\min(1,x^2)$，得
$$
     \|\min(1,TM)z_{r,j}\|^2\lesssim F_j(r+T)-F_j(r).
$$
若 $T\le a$，右边在 $a\le r\le 2a$ 积分至多 $T F_j(3a)$。取 $T=2^{-l}a$，乘 $2^{2l\gamma}$ 求和并补普通范数即证。$r\mapsto z_{r,j}$ 的右连续性来自对固定大层向量作右连续的交投影，故这些积分有定义。

例如若所求的统一上盖失败，记
$$
        H_j=\sup_{X,a>0} h_X(1/a)^2 F_{X,j}(a).
$$
取 $H_j\to\infty$ 的子列，每项选 $X,a$ 达其上确界的一半以上。由滑动幂与 (6)，可在 $[a,2a]$ 内选 $r$，令 $\zeta_j=z_{r,j}/\|z_{r,j}\|$，使
$$
 \boxed{\quad
   \|(1+aM)^\gamma\zeta_j\|\le C_\gamma,\qquad
   \|P_{r,k}\zeta_j\|\le C \sqrt{H_k/H_j}\quad (0\le k\le j).
       \quad}                                                       \tag{7}
$$
这里先固定任一 $\gamma<1/2$ 的正数，还可按可和权同时控制一列递增到 $1/2$ 的指数。后一式对每个固定 $k$ 趋零。可以先用 $\cos(tM)$ 小窗将 (7) 提高到任意固定质量图，半径扩大一个小固定比例，原系数严格不变。此时第二式的投影半径要保持向内的余量。若磨光窗宽 $\epsilon a$，对 $P_{r-\epsilon a,k}$ 的测试把窗移槽，仍有同一上盖。

## 保持系数的标量光滑代表

式 (4) 的证明给出一条方便的强极限。固定支在 $(-1/2,1/2)$ 的实偶光滑概率窗 $\psi$，令
$$
              v_R=\widehat\psi(RM) z_{R,0}.
$$
则 $v_R\in U_{3R/2,0}$，$c_X(v_R)=F_0(R)$，任给 $n\ge0$ 有
$\|(1+RM)^n v_R\|\le C_n/h(1/R)$。同时对所有 $R\ge 2r$，
$$
 \boxed{\quad
     \|P_{r,j}v_R-z_{r,j}\|\le
         C_{\psi,j}(r/R)^\eta/h(1/r).
      \quad}                                                        \tag{8}
$$
直接在 (4) 的测试估计对 $w$ 取上确界。所有 $j$ 共用一族实际标量波。因而所求上盖只需
$\liminf_{R\to\infty}\|E_{\Lambda\le r}v_R\|\le C/h(1/r)$
对全部 $X,r$ 一致成立。反过来，若系数上盖不成立，则
$$
       \sup_{X,r>0} h_X(1/r)
             \liminf_{R\to\infty}\|E_{\Lambda\le r}v_R\|=\infty .
$$
此处 $v_R$ 和长度算子均在相应的 $X$ 上取值。仅凭 (8) 不能将外面的大 $j$ 上确界与 $R$ 极限交换。

还有一份在 $j$ 增大时成本显式的估计。取 $j\ge1$，$w\in U_{r,j}$，$|t|\le(R-r)/2$，则
$$
 \boxed{\quad
  \left|\langle z_{R,0},(1-\cos(tM))w\rangle\right|
      \le \frac{C\|w\|}{h(1/R)}
            \min\{1,j^2t^2/(R-r)^2\}.
     \quad}                                                         \tag{9}
$$
确实 $p_{R,0}((R-r)\sin\theta)$ 为次数 $N\le2j-2$ 的三角多项式，在实轴上模至多 $\|z_{R,0}\|\|w\|$。在 $|\Im\theta|\le1/(1+N)$ 上至多多付 $e$，因为上、下半面分别乘 $e^{iN\theta}$、$e^{-iN\theta}$ 后各为一个单位圆盘的多项式。Cauchy 估计给二阶导数上界，零点一阶导数为零，故得 (9)。即使 $z_{R,0}$ 无质量二阶图，也可直接用此式估计二阶差商。

## 若统一上盖失效，纯零自旋也产生局部逃逸

记 $\delta_-=\alpha-1/2,\ \delta_+=\beta-1/2$，其中 $0<\delta_-\le\delta_+<1/4$。取共同的滑动幂常数 $C_h\ge1$ 使
$$
 \frac{h_X(b)}{h_X(a)}\le C_h\,L(b/a),\qquad
     L(T)=\max(T^{\delta_-},T^{\delta_+})
                                   \quad(a,b,T>0).
$$
若 $\sup_j H_j=\infty$，则有实际切线列 $X_i$、长度 $s_i>0$ 和真零自旋的翻号奇波 $\xi_i$，使同一列同时满足
$$
 \boxed{\begin{aligned}
    S_i\xi_i&=0,\qquad
       \|E_{\Lambda_i\le s_i}\xi_i\|=1,\\
    \|E_{\Lambda_i\le T s_i}\xi_i\|
       &\le
        \begin{cases}
              1& (0<T\le1),\\
              2C_h T^{\delta_+}& (T>1),
         \end{cases}\\
    \|(s_i M_i)^\gamma\xi_i\|
       &\longrightarrow0 && (\gamma\ge\delta_+),\\
    \|P_{T s_i,k}\xi_i\|
       &\longrightarrow0 &&(T>0,\ k\ge0\text{ 任意固定}).
 \end{aligned}}                                                     \tag{10}
$$
这里的 $P$ 在 $X_i$ 上取，$k$ 为整数。这些波各自还有有限的长度上界，可依 $i$ 增长。第二行在 $0<T<1$ 只给普通上盖，未得到共同的小幂。

确实由 (8) 后的必要条件，取 $X_i,r_i,R_i$ 使
$$
    h_{X_i}(1/r_i)
               \|E_{\Lambda_i\le r_i}v_{R_i}\|\longrightarrow\infty .
$$
对每个 $i$ 固定这份标量波。将上式的 $r_i$ 改为 $s\ge r_i$ 作上确界。它有限，因为普通范数有限且 $h_{X_i}(1/s)$ 有界。选 $s_i\ge r_i$ 使
$D_i=h_{X_i}(1/s_i)\|E_{\Lambda_i\le s_i}v_{R_i}\|$
至少为该上确界的一半。记
$\xi_i=v_{R_i}/\|E_{\Lambda_i\le s_i}v_{R_i}\|$。
对 $T\ge1$ 有 $\|E_{\Lambda_i\le T s_i}\xi_i\|\le 2h_{X_i}(1/s_i)/h_{X_i}(1/(T s_i))$，给 (10) 第二行。对 $T<1$ 用包含。

以 $C_0$ 为 (1) 中 $j=0$ 的常数，$B_\gamma=\sup_{x\ge0}x^\gamma|\widehat\psi(x)|$，故 $B_0=1$。由 (8) 前的普通范数上盖，
$$
     D_i\le C_0\frac{h_{X_i}(1/s_i)}{h_{X_i}(1/R_i)}
          \le C_0 C_h L(R_i/s_i).
$$
故 $R_i/s_i\to\infty$。再用 (8) 前的质量图上盖，对每个固定实数 $\gamma\ge0$，在 $R_i\ge s_i$ 时
$$
       \|(s_iM_i)^\gamma\xi_i\|
              \le C_0 C_h B_\gamma D_i^{-1}(s_i/R_i)^{\gamma-\delta_+}.
$$
特别 $\gamma=\delta_+$ 已趋零。对任意 $T>0,k\ge0$，在 $R_i\ge 2T s_i$ 时，按 (8) 和 (1) 有
$$
          \|P_{Ts_i,k}\xi_i\|\le
                \frac{C_h L(T)}{D_i}
                     \big(C_k+C_{\psi,k}(T s_i/R_i)^\eta\big).
$$
这也给固定 $k$、$T$ 遍历任意有界正区间的一致收敛，无需另取子列。

使用 t16w [长度截断 (3)](../../20261211-conformal-locality/horizon/confined.md#长度截断) 还得到局部质量型上盖。对任意固定光滑实窗 $f$，在 $[0,1]$ 等于一，在 $[2,\infty)$ 等于零，取 $F_i=f(\Lambda_i/(T s_i))$。对每个固定 $T>0$ 有
$$
       \limsup_i \|s_iM_i F_i\xi_i\|
         \le 2 C_h \|f'\|_\infty T^{-1}\max(1,(2T)^{\delta_+}).
                                                                    \tag{11}
$$
确实平方后出现的 $\Re\langle s_i^2M_i^2\xi_i,F_i^2\xi_i\rangle$ 由 (10) 趋零，剩下的梯度项正是 $T^{-2}\|f'(\Lambda_i/(T s_i))\xi_i\|^2$。这里 $F_i\xi_i$ 未必仍为零自旋。

## 任意方向的旋转光滑外波

将 (10) 以 $s_i$ 作长度单位。写 $m=s_i M_i,\ L=\Lambda_i/s_i$，外动量 $b,k,\mathbf p,E$ 均已乘 $s_i$，用酉换元保持 $db\,dk/b=d^2\mathbf p/E$ 的物理范数。取
$f\in C_c^\infty(\mathbb R^2\setminus\{0\})$，在无旋转推进标架上定义 $u_i(f)(\mathbf p)=f(\mathbf p)\xi_i$。这是普通物理波，但全局范数不要求一致。对一切方向 $n$，令 $Q_n'=Q_{n,i}/s_i$，在该轴的适配标架
$Q_n'=b(Y^2+L^2)$，$Y=i\partial_k$。则对 $T>0$ 一致有
$$
 \boxed{\begin{aligned}
    \|E_{Q'_n\le T}u_i(f)\|&\le C_f(1+T^{\delta_+/2})+o_i(1),\\
    f\ne0:\qquad
    \liminf_i\inf_n\|E_{Q'_n\le T_f}u_i(f)\|&>0
                         \quad\text{对某固定 }T_f<\infty .
 \end{aligned}}                                                    \tag{12}
$$
在统一外支撑 $|\mathbf p|\le A$ 上，上盖的 $C_f$ 可取 $C_A\|f\|_\infty$，误差上盖为
$C_A\|f\|_{C^1}\|m^{1/2}\xi_i\|$。因 $S_i\xi_i=0$，任意固定阶的物理转动导数也只须对 $f$ 取相应导数。于是任一 $\sigma>\delta_+/2$ 时，$(1+Q'_n)^{-\sigma}$ 乘在这些波或其旋转导数的左边，范数都有共同上盖。此处旋转先于截断。

具体在 $n$ 的适配标架，$u_i(f)$ 为
$$
       f(\mathbf p_m)\xi_i,\qquad
        \mathbf p_m=\big((m^2+k^2)/(4b)-b\big)n+k n^\perp .
$$
记 $u^0_{n,i}(f)=f(\mathbf p_0)\xi_i$。由于真实零自旋没有换轴相位，
$$
         \|u_i(f)-u^0_{n,i}(f)\|
                     \le C_A\|f\|_{C^1}\|m^{1/2}\xi_i\| .
$$
对 $0<m\le1$，两项任一非零即有 $b\le C_A,\ |k|\le C_A\sqrt b$。误差平方的外积分至多
$C_A\|f\|_{C^1}^2\int_0^{C_A}\min(1,m^4/b^2)b^{-1/2}db\le C_A'\|f\|_{C^1}^2 m$。
对 $m>1$ 两项分别按各自壳测度估计，$d^2\mathbf p/E\le d^2\mathbf p/|\mathbf p|$ 即可。用 (10) 得误差趋零。

对 $u^0_{n,i}(f)$，固定 $b$ 时可放宽到 $L\le\sqrt{T/b}$，故范数平方至多
$$
        C_A\|f\|_\infty^2\int_0^{C_A}
                    b^{-1/2}(1+(T/b)^{\delta_+})\,db .
$$
这只须 $\delta_+<1/2$。下盖反取 $L\le1$、$b(1+Y^2)\le T$。第一份内部范数恰为一，第二份外范数在 $T\to\infty$ 时趋于
$\|f\|_{L^2(d^2\mathbf p/|\mathbf p|)}$。外波随 $n$ 在固定 $db\,dk/b$ 空间中范数连续，来自同一份零质量壳上的空间转动，故收敛在圆周上一致。以上即 (12)，负幂结论按二幂带求和。

## 每个固定的全向共同带都消去这些外波

仍在 $s_i$ 单位下。用 12 [Casimir 分解 (1)–(5)](../casimir.md) 和 t16x [全角式 (4)–(5)](../../20261211-ising-kac-fold/mellin/whole.md)。记 $P^{\rm all}_{i,\lambda}$ 为全部 $Q'_n\le\lambda$ 的谱空间之交的投影。区别于内部的 $P_{Ts_i,k}$。则对每个固定 $\lambda>0$，
$$
       \boxed{\qquad
             \|P^{\rm all}_{i,\lambda} u_i(f)\|\longrightarrow0 .
             \qquad}                                               \tag{13}
$$
故 (12) 的下盖只在各单向上成立。还可以把 (13) 中的投影换为任意固定两条不同光线的固定有限上端之交，由[两向预算 (1)–(2)](triangle.md) 即得。

先把 $f$ 限在一枚实验室角 $a\in\mathbb Z$，写
$f(\mathbf p)=e^{-ia\phi} f_a(|\mathbf p|)$，$N=|a|$。共同带保持空间转动，故在 (13) 的范数对偶中只须取同角的共同带单位波 $v$，并可只取磁翻号奇。用全角式的无旋转推进标架，记 $F_j(E)$ 为静止自旋 $j$ 的整径向函数，此处质量记 $m$。零行的物理振幅为
$e^{-ia\phi}(E^2-m^2)^{N/2}F_0(E)$。下文按质量直积分读向量，所有误差对 $v,i$ 一致。

取 $\chi(m)$ 为固定实偶 Gevrey 窗，$\chi(0)=1$，余弦原像支在 $[-1,1]$，快降指数大于 $1/2$。全角式给
$w_{0,l,q}=[\zeta^l E^q]G_\zeta(E)$，其中 $G$ 为在关系 $k^2=4b(E-b)-m^2$ 下取横动量偶项，$\zeta=(2b)^{-1}$。对任何固定有限 $l,q$，
$$
              \sup_v|\langle\xi_i,\chi(m)w_{0,l,q}(v)\rangle|
                                      \longrightarrow0 .           \tag{14}
$$
这里须用到比逐向量稠密稍强的统一逼近，说明如下。按 Casimir 稿将 $F_j$ 分成 Jacobi 阶 $h\ge \max(N,|j|)$ 的各项，固定 $h$ 的相应系数乘 $\chi$ 后在 $U_{s_i,h}$，按该稿 (5) 有一致普通范数。因此按 (10) 每个固定 $h$ 的配对趋零。对尾项，记 $d=\max(N,|j|)$，$A_j(m)$ 为该稿的能量二次范数。该稿 (3)–(5) 的证明对 $h>H$ 的项之和可多取因子 $2^{-H}$。事实上 $E^p$ 单项只在 $h\le d+p$ 时有贡献，故指示可用 $2^{-H}2^{d+p}$ 上盖。把 $F_j$ 的 Taylor 圆盘扩大固定倍数以吸收 $2^p$，$2^d$ 连同 $(C(1+m))^d$ 仍由 $(2d)!$ 吸收，给出
$$
       2^{-H} C_{\lambda,a,l,q}
               e^{C_{\lambda,a,l,q}\sqrt{1+m}} A_j(m).
$$
乘 $\chi$ 后对 $j$ 平方和及质量积分即得 $O(2^{-H})$ 的普通范数尾。尾向量仍在 $L\le1$，所以与 $\xi_i$ 配对只付一。整段论证对于直接以 $[\zeta^l]G_\zeta(E)$ 替代 $w_{0,l,q}$ 也成立，在 $E$ 的固定紧段上一致。具体地在 $E$ 的较大固定圆上作同一估计，Casimir (3) 中的 $2(1+m)$ 可按该处多项式证明换成 $D(1+m)$，$D$ 固定。再将 Taylor 级数按较小半径绝对求和。特别每个固定 $h$ 的长度和自旋支撑由闭性保留。无需 $E$ 随 $m$ 走到高能端。

选 $0<c<C$ 包含 $f_a$ 的支撑于内部。对 $E\in[c,C]$ 取内部波
$$
          W(E)=\chi(m)\sum_{l=-N}^{N}(2E)^{-l}
                                   [\zeta^l]G_\zeta(E).
$$
由上述统一估计，$\sup_{v,E}|\langle\xi_i,W(E)\rangle|\to0$。在静止零行，四根式 (4) 一共 $2N$ 个根，分成 $N$ 对，故横向偶部的 Laurent 次数全在 $[-N,N]$。具体 $k^{2p}$ 换成 $(4b(E-b)-m^2)^p$，分母仅 $b^N$，分子关于 $b$ 的次数至多 $2N$。在 $m=0$ 的多项式中代 $b=E$ 时横频为零，余下值为 $(-E)^N$。此处只对已知标量多项式作零质量代入，未用 $F_0$ 在不同质量间连续。故在 $0<m<c/2$，
$$
            W(E)_0=\big((-E)^N+O_{a,c,C,\chi}(m)\big)F_0(E).
$$
同一紧段上 $\|F_0(E)\|\le C_{\lambda,a,c,C} A_0(m)$，且
$(E^2-m^2)^{N/2}f_a(\sqrt{E^2-m^2})=E^N f_a(E)+O_f(m^2)$。取充分小固定 $m_0<c/2$，保证 $m\le m_0$ 时真实窗非零所需能量均在 $[c,C]$。用 $dE\,d\phi$ 积分，得到
$$
 \left|\langle u_i(f),v\rangle
       -2\pi(-1)^N\int_c^C\overline{f_a(E)}
                   \langle\xi_i,W(E)\rangle\,dE\right|
          \le C_{f,\lambda,\chi,m_0}\|m\xi_i\|.
$$
若角测度取归一平均则删去 $2\pi$。这里 $m>m_0$ 的两项分别按普通范数和
$\|E_{m>m_0}\xi_i\|\le m_0^{-1}\|m\xi_i\|$ 处理。上式右侧趋零即证单一角频情形。一般 $f$ 以有限角和作 $C^1$ 逼近，支撑保留在同一圆环。因共同投影被任一固定单向投影上盖，(12) 控制剩余项，故得 (13)。

## Poincaré 群的紧集与单向逼近

在上述长度单位中，$g$ 取保向保时 Poincaré 群元，$U_i(g)$ 为物理酉，$U_0(g)$ 在 $d^2\mathbf p/|\mathbf p|$ 上是零质量标量的通常拉回与平移相位。任意固定紧集 $K$ 上有
$$
 \boxed{\quad
      \sup_{g\in K}\|U_i(g)u_i(f)-u_i(U_0(g)f)\|
                      \longrightarrow0 .
       \quad}                                                       \tag{15}
$$
对 $g$ 做任意预定有限次光滑群微分同样成立。确实在小 $m$ 上，在壳的空间坐标记动量为 $p_m=(\sqrt{m^2+|\mathbf p|^2},\mathbf p)$，用 $g=(x,A)$ 则相应外波为
$e^{ip_m\cdot x} f((A^{-1}p_m)_{\rm space})$。紧集中的群元将零质量壳的紧环带送入共同紧环带，故小质量仍然成立，相关各阶导数与零质量值的差在此支撑内为 $O_{f,K}(m^2)$。质量下端以外用壳测度不变性和支撑条件，有限阶微分至多多付 $C_{f,K}(1+m)^d$，$d$ 依阶数而定。由 (10) 这些部分的普通范数全趋零。按 (12)–(13)，等式两边先取任意这些微分、后投单向或共同固定带的上盖也对 $g\in K$ 一致，因为 $U_0(g)f$ 的所需导数在共同紧环带的 $C^1$ 中组成紧集。

具体的逼近代价如下。取 $f\ne0,\ T\ge T_f$，$n_i$ 可变，置
$$
       e_i=E_{Q'_{n_i}\le T}u_i(f),\qquad
       D_{i,\lambda}=
                E_{Q'_{n_i}\le T}\mathcal H_i\cap
                         P^{\rm all}_{i,\lambda}\mathcal H_i .
$$
则 $0<\liminf_i\|e_i\|\le\limsup_i\|e_i\|<\infty$，对每个固定 $\lambda$，
$$
       \frac{\operatorname{dist}(e_i,D_{i,\lambda})}{\|e_i\|}
                                   \longrightarrow 1 .             \tag{16}
$$
这是因为 $e_i$ 与 $u_i(f)$ 在 $D_{i,\lambda}$ 上配对相同，故投影模不超过 (13) 左边。对每个 $i$ 固定时，12 [单向锐逼近 (1)](../sharp.md) 又给这份距离随 $\lambda\to\infty$ 趋零。因此只需对这类在截断前转动光滑、单向负图有界的波排除 (16)，就足以建立所求统一磁系数上盖。这里没有将共同投影与单向投影相乘来代替交投影，也没有宣称截断后的 $e_i$ 仍然一致转动光滑。

## 单向压缩的共同正测度

再沿一条子列，取 $\nu_i(d\ell)=\langle\xi_i,E_L(d\ell)\xi_i\rangle$ 在闭半轴上的模糊极限 $\nu$。由 (10) 可取同一列，$\nu([0,1])\ge1$，且
$\nu([0,T])\le C\max(1,T^{2\delta_+})$。前一项用上方连续紧支窗夹逼，后一项先取稍大区间。记 $f_n^0(b,Y)$ 为 $f(\mathbf p_0)$ 在 $k$ 上的酉 Fourier 变换。对每一方向 $n$、任意上述 $f,g$ 和连续 $a$ 满足 $|a(q)|\le C(1+q)^{-\rho}$、$\rho>\delta_+$，均有
$$
 \boxed{\quad
    \lim_i\langle u_i(f),a(Q'_n)u_i(g)\rangle
     =\int\frac{db\,dY}{b}\,
          \overline{f_n^0(b,Y)}g_n^0(b,Y)
             \int_{[0,\infty)} a\!\left(b(Y^2+\ell^2)\right)d\nu(\ell).
       \quad}                                                       \tag{17}
$$
确实由 (12) 后的普通范数误差与两边各取 $\rho/2$ 的负幂，可先改用两个零质量外波。支在紧段的 $a$ 时，长度积分对固定 $b>0,Y$ 由模糊收敛得到，且有 $C_a(1+b^{-\delta_+})$ 共同上盖，正是 (12) 所用的可积权。一般 $a$ 由二幂带一致去尾。亦可取固定 $T>0$ 的 $a=\mathbf1_{[0,T]}$，因对任意固定 $b,\ell$，等式 $b(Y^2+\ell^2)=T$ 只有有限个 $Y$，极限推前测度在门槛无原子。这个共同测度只确定单个光向压缩，未计算不同光向乘积。

**限制。** 式 (7) 给出统一上界失败时的一族质量紧向量。其切线和长度单位可以变动，且真交投影很小不等于普通小自旋投影很小。未证这些向量在长度窗中有强收敛子列。即使在同一切线上，两次普通截断也有 t16w [平行位移 (1)](../../20261211-conformal-locality/disk/parallel.md) 的非紧反测。这里仍缺不依赖 $j$ 的磁点系数上盖，未推出 Comparator C。
