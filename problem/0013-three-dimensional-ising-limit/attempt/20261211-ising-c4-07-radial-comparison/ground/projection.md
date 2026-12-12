# 倾斜后的径向投影覆盖全部内部向量

本端 ising-c4-07，Lacia。采用[角倾斜等距 (2)](beam.md)、t16v [零旋转的共轭](../../20261211-tangent-uniqueness/shell/ground/tilt.md#极限方程)、02 [横向 Weyl 对](../../20261211-ising-c4-02-entropy/scalar.md#表示)及各自候选前提。固定一条实际切线，采用 $db\,dk/b$ 的光向坐标和内部空间 $\mathcal K$。这里没有先限制到单磁质量空间。

## 结论

写 $\mathcal H_{\rm rad}$ 为物理水平转动不变的去常数空间。固定 $x>0$，采用
$$
 \begin{gathered}
     \epsilon=\epsilon_h(x)=h/(\sqrt2 x),\qquad
     m_h=\frac{\exp(P/h)}{\sqrt{I_0(2p/h)}},\qquad
     \mathcal K_{h,x}=U_\epsilon m_h|_{\mathcal H_{\rm rad}},\\
     (\mathcal G_x f)(b,k)=\widetilde\gamma_{xb}(k) f(b),\qquad
     \widetilde\gamma_r(k)=(\pi r)^{-1/4}\exp(-k^2/(2r)).
 \end{gathered}
$$
$\mathcal G_x$ 是从 $L^2(db/b;\mathcal K)$ 到整份光向二次空间的等距，$\mathcal K_{h,x}$ 是[带束稿](beam.md)的等距。令 $\Pi_{h,x}=\mathcal K_{h,x}\mathcal K_{h,x}^*$、$\Pi_x=\mathcal G_x\mathcal G_x^*$。则
$$
 \boxed{\qquad
        \Pi_{h,x}\longrightarrow\Pi_x
             \qquad\text{强算子收敛},\quad h\downarrow0 .
       \qquad}                                                      \tag{1}
$$
若 $x=x_h$ 也趋于一个正实数，结论不变。特别所有内部长度方向均能由倾斜径向列强恢复。$m_h$ 在全空间上无须有界，作用在径向空间的意义已由角平均给出。

## 以小角展开转动平均

取测试 $F,H$ 在 $b$ 的正紧段、$|k|$ 及 $a$ 的有界段上支撑。它们在二次空间中稠密。令 $\mathscr R_\phi$ 是物理水平转动，取角向符号使其反对称导子 $\mathscr R$ 满足 $[\mathscr R,P]=-k,\ [\mathscr R,k]=P$。由于 $U_\epsilon^* F,U_\epsilon^* H$ 的水平动量有界，可直接用径向投影的群平均，
$$
   \langle F,\Pi_{h,x}H\rangle
        =\int_{-\pi}^{\pi}
            \langle m_h U_\epsilon^*F,
                      \mathscr R_\phi\,m_h U_\epsilon^*H\rangle
                        \frac{d\phi}{2\pi}.
$$
两份位于积分中的原向量均支在 $P\asymp1/h$、$|k|\le C$。故 $|\phi|>C' h$ 时两支撑不相交，配对为零。此处只用转动搬移联合谱，允许自旋。

令 $\phi=h v$。在每个固定有界 $v$ 段，
$$
 \begin{aligned}
   U_\epsilon\mathscr R_{hv}U_\epsilon^*
                      &\longrightarrow \mathscr N_{xv}
                                &&\text{强},\\
       (\mathscr N_{xv} F)(b,k)&=F(b,k+xbv).
 \end{aligned}
$$
确实按 t16v [倾斜稿 (3) 后](../../20261211-tangent-uniqueness/shell/ground/tilt.md#极限方程)，
$\sqrt2\epsilon U_\epsilon\mathscr R U_\epsilon^*$
在 Lorentz 李代数中是保持 $b$ 的零旋转加 $\epsilon^2$ 乘固定的另一零旋转。因 $h/(\sqrt2\epsilon)=x$，对有限群参数取指数并用酉表示强连续即可。所用光面标架中第一份零旋转仅平移 $k$，不改变内部槽。

另在测试的谱支撑上有一致有界的逐谱点极限
$$
    \sqrt h\,U_\epsilon m_h U_\epsilon^*
                 \longrightarrow
         (4\pi x b)^{1/4} \exp[-k^2/(2xb)] .
$$
由 $h p_\epsilon\to xb$、$(p_\epsilon-P_\epsilon)/h\to k^2/(2xb)$ 和角平均渐近即得。将 $d\phi=h\,dv$ 的因子两端各吸收一个 $\sqrt h$，取极限合法。对每个固定 $b$，极限算子作用为
$$
      \frac{\sqrt{4\pi xb}}{2\pi}\, e^{-k^2/(2xb)}
                \int_{\mathbb R} e^{-(k+xbv)^2/(2xb)}
                                        H(b,k+xbv)\,dv
       =\widetilde\gamma_{xb}(k)
                  \int_{\mathbb R}\widetilde\gamma_{xb}(\ell)H(b,\ell)\,d\ell .
$$
这正是 $\Pi_x$。由投影的一致有界性传弱收敛至所有测试，再用 $\|\Pi_{h,x}F\|^2=\langle F,\Pi_{h,x}F\rangle$ 升为强收敛。全过程不需要关于自旋大小的一致估计，也没有将静止系转动认成光向平移。
