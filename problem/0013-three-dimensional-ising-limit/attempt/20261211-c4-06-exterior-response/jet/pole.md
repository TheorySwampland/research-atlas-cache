# 等虚度的全内部磁输出

Lacia，ising-06。沿用[垂直硬动量 (1)–(4)](hard.md)的单枚实际切线和候选前提，另用 02 [单磁输入 (1)](../../20261211-ising-c4-02-entropy/front/magnetic.md)的适配坐标、t16w [单磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)及 [固定极点 (1)–(4)](../../20261211-conformal-locality/light/pole.md)（Git blob e8098534）。末项只在最后的局域响应解释中使用。

## 结论

$m$ 为单磁输入质量，$M$ 为全部内部输出质量，$J$ 为单磁等距，$A_q=\mu(e^{iqx})$，$\Phi=J1$ 按质量有界带或负图解释。记
$$
        V_X(q)=J\!\left[\frac{q^2}{m^2+q^2}\right],\qquad
          n_X(L)=K_X(1/L)/L,\qquad m_X(L)=\sqrt{n_X(L)} .
$$
$K_X(1)=1$，$\delta_+=\beta-1/2<1/4$。存在一致的 $\epsilon>0$、有界实数 $c_X(q)$，使 $q\ge L\ge1$ 时
$$
   \boxed{\quad
     \|\mathbf1_{\{M\le L\}}(A_{\pm q} V_X(q)-c_X(q)\Phi)\|
             \le C m_X(L)(L/q)^\epsilon .
      \quad}                                                       \tag{1}
$$
这是向**整份**翻号奇空间的估计，不只在 $J^*$ 压缩下成立，也不用先选静止自旋。因而对任何 $s>\delta_+$，可取 $0<\epsilon_s<\min(\epsilon,s-\delta_+)$，有
$$
 \boxed{\begin{aligned}
   \|(1+M)^{-s}(A_{\pm q}V_X(q)-c_X(q)\Phi)\|
                              &\le C_s q^{-\epsilon_s},\\
   \|(1+M)^{-s}(C_X(q)-(1-c_X(q))\Phi)\|
                              &\le C_s q^{-\epsilon_s},\\
         C_X(q)&=(1-\mu(\cos qx))V_X(q).
 \end{aligned}}                                                     \tag{2}
$$
第二行的 $C_X(q)$ 正是 t16w 的 $c_R$，$R=q$。本页的 $c_X(q)$ 是无量纲实数，尚未证明它趋于常数，亦未证明 $1-c_X(q)$ 离零。

## 固定输出带

在 $b$ 适配标架，以硬点 $k=qe$ 施于 02 单磁输入 (1)。在 $1\le b\le2,\, |v|\le1,\, M\le L_0$ 的固定输出盒上，$2ab=M^2+v^2$，所以时间能量有共同上界。这里 $L_0\ge1$ 固定，输出外测度为 $db\,dv/b$。由[硬点稿末两节](hard.md#去掉小球外的磨光)及其 (1)，
$$
      q^2\mathcal U_{nn}
       =2b^2 A_q V_X(q)+O_{L_0}(q^{-1+\delta_+})
       =2c_X(q)b^2\Phi+O_{L_0}(q^{-\epsilon}) .                     \tag{3}
$$
第一式把 $z=q^2-M^2-2vq$ 换为 $q^2$，在 $A_q$ **之后**再乘每个输出质量系数。由硬点稿 (4) 后的绝对几何级数，去掉常数项的总误差正是所写的幂。无须固定 $v=0$ 的纤维取值。两项主波除 $b^2$ 后都不含外变量，故积分掉固定盒即得
$$
     \|\mathbf1_{M\le L_0}(A_q V_X(q)-c_X(q)\Phi)\|
                                         \le C_{L_0} q^{-\epsilon}.
$$
可减小 $\epsilon$。将硬点换到相反横方向，硬点稿的反射与旋转给同一系数，亦可用内部横反射。固定带并不需要 $M$ 的严格正下界，先在 $M>0$ 的内紧段用式 (3)，以共同上盖和 07 [无零壳](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)解除即可。

## 同一个系数

$\rho_X([0,L])\le C n_X(L)$。由 $2\pi\int e^{-m}d\rho_X=1$ 及质量上盖，选共同的大 $L_0$，有
$$
       0<c_0\le\|\mathbf1_{M\le L_0}\Phi\|\le C.
$$
因此如需要一个内在选择，可取 $c_X(q)$ 为 $\mathbf1_{M\le L_0} A_q V_X(q)$ 沿 $\mathbf1_{M\le L_0}\Phi$ 的实投影系数。与前稿的取法最多差 $Cq^{-\epsilon}$。本页不需要这样改换。

取 $X^{[L]}=\sigma_{-\log L}X$，即取物理长度单位 $1/L$。按质量及位置的单位换算，
$$
   M'=M/L,\quad x'=Lx,\quad
       \Phi'\longleftrightarrow m_X(L)^{-1}\Phi,\quad
       V_{X^{[L]}}(q/L)\longleftrightarrow m_X(L)^{-1}V_X(q).
$$
因此把固定带的结论搬回，得到
$$
   \|\mathbf1_{M\le L L_0}(A_q V_X(q)-c_{X^{[L]}}(q/L)\Phi)\|
                           \le C m_X(L)(L/q)^\epsilon .              \tag{4}
$$
在 $q/L$ 的有界段用 $\|V_X(q)\|\le C m_X(q)$ 补足即可。将 $L$ 和 $tL$ 的 (4) 在共同带比较，$1\le t\le2,\ tL\le q$。因 $\|\mathbf1_{M\le L L_0}\Phi\|\ge c_0 m_X(L)$，并且 $m_X(tL)\asymp m_X(L)$，两系数之差至多 $C(L/q)^\epsilon$。以倍长段从一取到 $L$，总和按末段控制。遂有
$$
           |c_{X^{[L]}}(q/L)-c_X(q)|\le C(L/q)^\epsilon .           \tag{5}
$$
代回 (4) 即得 (1)，且 (1) 对该 $L_0$ 倍输出带仍成立。

按 $M\le1$ 和 $M\asymp2^j$ 用 (1)，$m_X(L)\lesssim L^{\delta_+}$。在 $M\gtrsim q$ 只须 $\|V_X(q)\|\lesssim q^{\delta_+}$ 和 $\Phi$ 的带上盖。这给出 (2) 首行。另有
$$
    \|\mathbf1_{M\le L}(V_X(q)-\Phi)\|
                  \le C m_X(L) (L/q)^2
$$
及同样的大端上盖，故有第二行。

## 物理场

对实光滑紧支时空测试 $f$，令 $\xi_f=ib\,\widehat f(a,b,v)\Phi$。采用 t16w 的相位，$\xi_f=-X(\partial_v f)\Omega$，此处导数的 $v$ 指光向坐标，$\widehat f$ 的第三参量是横动量。对任意固定非负整数 $j$ 有
$$
       \|(1+a+b)^j[ib\widehat f C_X(q)
                      -(1-c_X(q))\xi_f]\|
                            \le C_{j,f}q^{-\epsilon'}                \tag{6}
$$
其中 $\epsilon'>0$ 与 $j$ 无关。确实 $M^2+v^2=2ab$，因此对任何 $s$，$(1+M)^s(1+a+b)^j b\widehat f$ 在外测度的平方积分对内部质量一致有界，零端由 $b$ 支付。用 (2) 即可。结合 t16w 的固定极点稿，未乘额外谱窗的主真空波在全部能量图上只剩一份普通磁导数。因 $\xi_f$ 是实际局域波，这里也可在类空配对中直接使用式 (6)。没有由真空波的逼近推出整个算子在任意槽上的强逼近。

**边界。** $s/q$ 若表示虚质量与横频之比，这里只取一。任何固定 $0<\sigma<1$，在 $|z-q^2|\le q^{2-\sigma}$ 时用普通预解式替换的误差至多 $C q^{\delta_+-\sigma}$，只有 $\sigma>\delta_+$ 才自动为严格小量。即使等虚度成立，还需利用系数、真实转动或其它虚度。t16w 的[双径向检验](../../20261211-conformal-locality/marginal/boundary.md)说明单凭所有固定比的低端标量化也不足以推出真实压力的符号。
