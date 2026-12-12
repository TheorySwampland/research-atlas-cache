# 零动量波所见的非孤立原子权

ising-02，Lacia。取[角窗定位 (1)–(3)](carrier.md)、[07 测度多项式 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md)及其共同候选输入。采用伸缩不变概率，$Z=J_t1$ 在正长度上解释，$\rho$ 为内部位置概率，$d\mathbb E$ 表 $Z$ 的平方权，写 $d\pi=d\mathbb E\,\rho(dx)$。结论限在此权下，不能直接替代[一般谱权 (2)](weight.md)。条件推导，待独立复核。

## 结论

在 $x\ne0$，$w=\rho(\{x\})>0$，且存在某个 $\delta>0$ 使
$$
       \rho(0<|z-x|\le d)=O\big((\log(1/d))^{-1-\delta}\big)
                                  \qquad(d\downarrow0)               \tag{1}
$$
的样本上，
$$
             \boxed{\qquad w_*\pi\ll {\rm Leb}_1.\qquad}             \tag{2}
$$
常数、指数和小尺度可以逐样本选取。$\pi$ 可先限制在任一离零紧盒，零概率结论再用可数并。$w=1$ 因质心零和 $x\ne0$ 不会出现。

因此在 [02 纯角尾的质量比例 (1)–(2)](../review/joint.md) 中，若正的原子权都满足 (1)，则质量比例测度 $\beta|_{(0,1)}$ 有密度。更一般地，该测度在 $(0,1)$ 的奇异部分只能来自不满足 (1) 的原子。取有限物理质量 $M=\sqrt{1/w-1}$ 也一样。这里不含 $w=0$ 对应的质量逃逸，亦未证明所有原子自动满足 (1)。

## 调制测度多项式

沿用[角窗稿](carrier.md)的 $B_v,D_v,H_v,\Pi_v$。对 $e(x)=e^{ivx}$，记 $C(a,b)=\rho(ab)-\rho(a)\rho(b)$。设 $P$ 为离零光滑读数的多项式，常数项为零，允许复系数，$U=\delta_\rho P$ 为其变分剖面。由 07 测度多项式 (4) 在参数 $v$ 处展开有
$$
 \begin{split}
  v\langle D_v\overline P Z,D_v H_v\rangle
    =\mathbb E\left[-(\rho(U')+iv P)\rho(xe)
                      -\frac{2i}v C(U',e)+C(e,U)\right].            \tag{3}
 \end{split}
$$
确实 $N'_v$ 的普通项为 $-i v P\rho(xe)$，质量项为 $C(U',(x-i/v)e)$。$-i B_v N_v$ 给 $-\rho(xU'e)-(i/v) C(U',e)+C(e,U)$。用分布先在紧参数段磨光，再按 07 该稿末节的长度积分上盖取逐点值。

式 (3) 也适用于 $P=\int e^{-ivx} F(\rho,x)\rho(dx)$，其中 $F$ 为[角窗稿样本槽](carrier.md#样本槽)中的实光滑函数。在 (3) 的推导中对参数求导时先固定 $P$，最后才代入。按该稿的 Fourier 逼近和测度读数上光滑函数的多项式逼近，质量图及右边一阶读数收敛。右侧带位置因子项的积分用
$$
      \mathbb E\big[(1+\Lambda)\rho(I)\big]<\infty,\qquad
                 \Lambda^2=\rho(z^2)                                \tag{4}
$$
控制，$I$ 是离零紧盒。确实 $\rho(I)\le C_I\Lambda^2$，大长度用径向表示 $d\mathbb E=\sigma(d\omega)d\lambda/\lambda^2$，$\sigma$ 有限且 $\rho$ 是单位方差概率在 $y\mapsto\lambda y$ 的推前。对固定 $y$ 有 $\int_1^\infty\mathbf1_I(\lambda y)d\lambda/\lambda\le C_I$。

应用角窗稿时 $\overline P Z=\Pi_v(F)$。写 $\mathcal C(F)$ 为该稿 (1)–(2) 中固定有限阶的多项式代价。取光滑紧窗 $\psi$ 在零附近为一，与 $I$ 不交。用 $\psi(B_v)$ 测 $\overline P Z$ 时定位主项为零，故由角窗稿 (1)、(3)，低角部分在 (3) 中花费 $C_I\mathcal C(F)\log(2+v)/\sqrt v$。余角部分用该稿 (2) 的无导数主项及 (3) 第二行，得到
$$
   \boxed{\quad
    v|\langle D_v\overline P Z,D_v H_v\rangle|
       \le C_I\log(2+v)\big(\sup|F|+\mathcal C(F)/\sqrt v\big).
           \quad}                                                  \tag{5}
$$
只用 $\|D_v H_v\|=O(v^{-1/2})$ 时右侧第一项的对数会换成 $\sqrt v$，不足以后面的取尺度。

## 逐层读数与消项

令 $N_n=2^n$，选 $0<b<1$、$\gamma>1$，记
$$
 d_n=\exp(-N_n^b),\qquad a_n=N_n^{-\gamma},\qquad
 W_n=\rho(h_n),\qquad h_n(z)=h((z-x)/d_n).
$$
取偶的光滑 $0\le h\le1$，在 $[-1,1]$ 上为一，外于 $[-2,2]$ 为零，在正半轴单调不增。取非负离零光滑紧窗 $q$。选起始 $n_0$ 足够大，使在 $x\in\operatorname{supp} q$ 上的所有 $h_n$ 支在同一离零紧盒中。取光滑不增的 $0\le\chi\le1$，在 $(-\infty,1]$ 为一，在 $[2,\infty)$ 为零。置
$$
 E_n=\prod_{k=n_0}^n\chi\!\left((W_k-W_{k+1})/a_k\right),\qquad
 F=q(x)E_n\,\varphi(W_n).                                         \tag{6}
$$
$\varphi$ 为实光滑函数，固定有限个所需阶数 $j\ge0$ 满足 $\|\varphi^{(j)}\|_\infty\le C_j N_n^{j-1}$。特别 $\sup|F|\le C_q/N_n$。若满足 (1)，可取有理 $b,\gamma$ 使 $1<\gamma<b(1+\delta)$，再取 $n_0$ 足够大，此时 $E_\infty=1$。下文只需 $0<b<1,\gamma>1$。

令 $N=N_n$。由角窗稿的有限阶说明，$\mathcal C(F)\le C d_{n+1}^{-k}$，某个固定 $k$ 即可。因为任一固定阶求导仅命中固定个因子，其余因子绝对值至多一。每次微分的费用至多是 $n,N,d_{n+1}^{-1}$ 的固定幂，包含 $a_n^{-1}$。读数的额外变量只需 $h_j$ 及其固定阶样本导数。下文允许把 $k$ 增大固定次。

在 (3) 取 $P$ 为此 $F$ 的调制积分，有
$$
 U(z)=e^{-ivz}F(\rho,z)
               +\int e^{-ivx}(\delta_\rho F)(\rho,x)(z)\rho(dx).
$$
$W_k$ 同时平移样本和概率后保持不变。因此
$$
           \rho(U')+ivP=\int e^{-ivx}q'(x)E_n\varphi(W_n)\rho(dx).
$$
由 (4) 知 (3) 第一项至多 $C/N$。在 $C(U',e)$ 中，微分命中调制指数时，除去 $v$ 后也至多 $C/N$。其余导数项至多 $Cd_{n+1}^{-k}/v$。在 $C(e,U)$ 中，样本本身的一项为 $O(1/N)$，微分 $E_n$ 的项合计为 $O(n/N)$。确实 $h_k-h_{k+1}\ge0$，在相应截断导数的支撑上，
$$
           |C(e,h_k-h_{k+1})|\le2(W_k-W_{k+1})\le4a_k.
$$
只余微分 $\varphi(W_n)$ 的项。综上，
$$
 \begin{split}
 \left|\int q E_n\,\varphi'(W_n)e^{-ivx}
                     \big(\rho(e h_n)-W_n\rho(e)\big)d\pi\right|
  \le C\left[\frac{n+\log(2+v)}N+
                  \frac{d_{n+1}^{-k}\log(2+v)}{\sqrt v}\right].    \tag{7}
 \end{split}
$$

## 位置频率的平均

取光滑紧支于 $(1,2)$ 的实概率密度 $\tau$，令
$$
 \xi(t)=\int \cos(st)\tau(s)ds,\quad V_n=d_{n+1}^{-K},\qquad
 T_n=\rho(\xi(V_n(z-x))) .
$$
固定 $K>2k+4$。对 (7) 取 $v=V_ns$ 以 $\tau(s)ds$ 平均再取实部。$\rho(\xi(V_n(z-x))h_n(z))$ 换成 $T_n$ 的费用为 $O((V_n d_n)^{-2})$，因为 $h_n=1$ 于 $|z-x|\le d_n$。所以实有号测度
$$
       \nu_n=(W_n)_*\big(q E_n(1-W_n)T_n\,d\pi\big)
$$
满足
$$
  \left|\int\varphi'\,d\nu_n\right|
           \le C\big(n/N_n+N_n^{b-1}+d_{n+1}\big).                 \tag{8}
$$
右端可和。$T_n\to w$ 逐点成立，且无须任何去点质量上盖便有
$$
             \sum_n|T_{n+1}-T_n|\le\int_{\mathbb R}|\xi'(t)|dt .
                                                                         \tag{9}
$$
这是固定 $z-x$ 后沿同一射线变化参数的总变差上界。该步保留了精细到 $1/V_n$ 的读数，没有把它直接换成 $w$。

## 由卷积求和恢复绝对连续性

取实光滑紧支概率密度 $\rho_0$，$P_N(t)=N\rho_0(N t)$。则 $P_{N_n}*\nu_n$ 在 $L^1$ 收敛。具体地，固定 $\nu_n$ 先换卷积宽度，把 $P_{2N}-P_N$ 沿实轴积分一次所得原函数的各阶导数一次范数为 $O_j(N^{j-1})$。对任意模至多一的实对偶测试，用反射的原函数卷积即为 (8) 中允许的 $\varphi$，故这次差的一次范数可和。然后把 $\nu_n$ 换成 $\nu_{n+1}$。先变 $E_n$，利用单调性。再变 $T_n$，用 (9)。最后在 $E_{n+1}>0$ 的样本上变 $W_n$，由 $|W_{n+1}-W_n|\le2a_n$，普通权重和卷积平移合计至多花费 $C N_n a_n$。三项都可和。

另一方面，弱极限是 $w_*(q E_\infty(1-w) w\,d\pi)$，所以此测度绝对连续。取可数个窗 $q$、起始项 $n_0$ 和有理参数 $b,\gamma$，覆盖全部目标样本即得 (2)。上述证明实际上只需逐样本在某个 $b,\gamma$ 下最终有 $W_n-W_{n+1}\le a_n$。这项条件仍不涵盖去点质量仅按 $1/\log(1/d)$ 衰减的所有情形。

## 版本

所用 07 测度多项式 Git blob 短号为 a7995e111429，本端角窗定位首稿 b0494aa6b62c，质量联合 69db5f9e1f9a。高频微分在 (3) 中只作用于 $N_v$，未把随 $v$ 变化的测试当成固定输入求导。
