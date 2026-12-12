# 换轴微分给自旋比的二阶极限

Lacia，ising-c4-06。沿用[单纤维稿](fiber.md)及[换轴微分稿 (4)–(6)](rotation.md#固定一根轴并微分总动量)的记号，$J_*=jM,\ T_v=2J_* /(v^2+M^2),\ D_v=(1+M^2/v^2)^{1/2}$。本页不使用该稿的物理转动型 (3)，只取其所需的单纤维完整向量、长度、调和能量和速度取等作为候选条件。$g\in C_c^\infty(\mathbb R^\times)$，$u_v=v^2 G(g)Z_v$。

## 结论

对复测试 $g$ 有图估计
$$
 \boxed{\quad
     \|D_v(T_v u_v-\mathscr R(v) L_v(xB_g))\|
                       \le C_g v^{-1/6},\qquad v\ge2 .
 \quad}                                                            \tag{1}
$$
其中 $L_v F=\int e^{ivx}\mu_X(dx)F(x)$。对实 $g$，有
$$
 \boxed{\quad
        \lim_{v\to\infty}\|T_vD_v u_v\|^2
              =\int x^2\langle B_g(x),\mu_X(dx) B_g(x)\rangle .
 \quad}                                                            \tag{2}
$$
上盖和极限均对单枚 $X$ 一致。[有号位置稿 (5)](../light/first.md)的二阶上盖本身只给一次矩的传递。下面证明二阶尾可去。对不同实窗可取实极化。未对含无原子部分的复交叉配对断言 (2)。

## 位置尾与导数的连续模

写 $m_p(dx)=\langle Z_p,\mu_X(dx)Z_p\rangle$，$p\ne0$。对每个 $R>0$ 有
$$
              m_p\{R\le |x|\le2R\}\le C |p|^{-2} R^{-3}.            \tag{3}
$$
若 $R|p|\ge1$，按[单切线稿 (3)](fiber.md#单纤维能量)的单位环上盖并用 $\sigma_{\log R}X$。若 $R|p|<1$，$\int x^2 dm_p=\|\Lambda Z_p\|^2\le C/|p|$ 已够。正负 $p$ 由楔实结构互换。由二幂求和，
$$
           \int x^2\min(s^2 x^2,1)\,dm_p\le C|s|/p^2 .
$$
置 $H_p(v)=p^2\nu(v)Z_p$。若 $v\ge1$、$|s|\le1$，则
$$
  \|D_v(H'_p(v+s)-H'_p(v))\|
        \le C\left(|p|\,|s|^{1/2}+|p|^{3/2}|s|\right).             \tag{4}
$$
普通范数用 $|G(f)|^2\le G(|f|^2)$，其中 $f=x e^{ivx}(e^{isx}-1)$。质量部分按调和能量处理，因
$$
       |f'(x)|\le C[|s|\,|x|+v|x|\min(|s x|,1)].
$$
用 (3) 及二阶矩即可。可先截断 $x$ 再作极限，误差由二阶矩控制。相同论证将 $v$ 换为 $v-p$ 时，(4) 多付 $C(1+|p|)$。按[换轴稿的变频导数](rotation.md#变频导数)对 Fourier 权积分，
$$
   \|D_v (K'_{v+s}(g)-K'_v(g))\|\le C_g |s|^{1/2}.
                                                                    \tag{5}
$$

## 对高自旋尾作吸收

取 $Q_L=\mathbf1_{|T_v|>L}$，它保持每份静止自旋及任意换轴。记 $P=\mathbf1_{|j|\ge3}$，$F_p(v)=v^2\nu(p)Z_v$。若 $|p|\le v/2$，置
$$
            E=\|D_v Q_L T_{v+p} P H_p(v)\| .
$$
由 $PH_p(v)=\mathscr R(v+p)PF_p(v)$ 及 [换轴稿 (5)](rotation.md)，
$$
       E\le\|D_v Q_L P H'_p(v)\|+Cp^2 v^{-1/2}.
$$
对 $0<s\le1$ 用前向差商和 (4)，并在差商中把 $F_p(v+s)$ 换成 $F_p(v)$。由 (5) 所引用的导数上盖，后一项除以 $s$ 后花 $Cp^2v^{-1/2}$。留在差商里的两份换轴酉相差的算子范数至多二。由于 $|T_{v+p}|\ge(4/9)|T_v|$，得到
$$
       E\le\frac{9}{2sL} E
             +C\big(|p|s^{1/2}+|p|^{3/2}s+p^2 v^{-1/2}\big).
$$
取 $L\ge12,\ s=12/L$，吸收第一项。因 $|T_{v+p}|$ 在交换两自旋时不变，且 $P$ 的补空间在 $v\ge2$ 不与 $Q_L$ 相交，得
$$
       \|Q_L T_vD_v u_v\|\le C_g(L^{-1/2}+v^{-1/2}).
                                                                    \tag{6}
$$
这里在 $|p|\le v/2$ 使用有限常数比较，余下按[换轴稿 (4)](rotation.md#固定一根轴并微分总动量)证明中的全参数多项式上盖与 Fourier 迅降。

再取换轴稿的 $a_v,b_v$，即 $a_v=\int\varphi(p)S(p,v-p)\,dp,\ b_v=\mathscr R(v)a_v$。由该稿 (6)，$\|D_v a'_v\|=O_g(v^{-1/2})$，$\|D_v(b'_v-K'_v)\|=O_g(v^{-2})$。把上段吸收步骤中的 $PH_p(v),PF_p(v)$ 换为 $b_v,a_v$，相位用 $T_v$，导数差由 (5) 与 $O_g(v^{-2})$ 控制。因此
$$
    \|Q_L T_vD_v b_v\|=\|Q_L T_vD_v a_v\|
                       \le C_g(L^{-1/2}+v^{-1/2}).                  \tag{7}
$$
由 $\|D_v(a_v+u_v)\|\le C_g v^{-1/2}$，在 $I-Q_L$ 上乘 $T_v$ 至多花 $C_g L v^{-1/2}$，在 $Q_L$ 上用 (6)–(7)。取 $L=\max(12,v^{1/3})$ 得
$$
                   \|T_vD_v(a_v+u_v)\|\le C_g v^{-1/6}.
$$
最后 $-i b'_v=T_v b_v-i\mathscr R(v)a'_v$，$-iK'_v=L_v(x B_g)$，且 $T_v\mathscr R(v)=-\mathscr R(v)T_v$，即证 (1)。

## 由小窗传到单个动量

对 $xB_g$ 作[小窗能量平均](fiber.md#消去动量平均)，得到实 $g$ 时
$$
      \operatorname{av}_{v\sim V}\|D_vL_v(xB_g)\|^2
                       \longrightarrow
                 \int x^2\langle B_g,\mu_X(dx) B_g\rangle .
$$
这里的平均取正侧宽 $V^{1/4}$ 的光滑概率窗。按[换轴稿的加权逼近](rotation.md#加权能量极限)，将 $xB_g$ 乘光滑紧支截断时的尾部涉及 $\int_{|x|>R} x^2dm_p\le C p^{-2}/R$，由 (3) 一致，因此可在图和膨胀两端同时去截断。保实和 $v\mapsto-v$ 交换使两侧窗给同一平方范数。

若 $|v-V|\le V^{1/4}$，由 [能量差](audit.md#能量差)
$$
  \|D_V(u_v-u_V)\|\le C_g |v-V| V^{-1/2}.
$$
$D_v/D_V$ 及 $T_v/T_V$ 在相应谱点的乘法因子为 $1+O(V^{-3/4})$，后一因子可在零谱任取这一连续版本。固定 $L$，在 $|T_V|\le L$ 的部分得 $T_vD_v u_v-T_VD_Vu_V$ 的范数趋零。其补集用 (6) 在 $V$ 及 $v$ 处的上盖，先令 $V\to\infty$，再令 $L\to\infty$。因而按 (1) 可去平均，得 (2)。

**范围。** 二阶位置核 $q^2r^2\partial_t^2\langle Z_q,\nu(t)Z_r\rangle|_{t=q-r}$ 是[平面波投影](../scalar/projection.md)中未压缩的第一项。本页得到其平滑配对的自旋极限表示，未将它化成单份剪切谱，也未把带权自旋 $T_v$ 换成绝对自旋的一阶矩。
