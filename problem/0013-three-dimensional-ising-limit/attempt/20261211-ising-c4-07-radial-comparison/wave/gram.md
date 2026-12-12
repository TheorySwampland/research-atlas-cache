# 调和波给出的精确内积与高自旋障碍

采用 [c4-02 的接触稿 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)、[调和近似 (1)、(3)、(4)](../../20261211-ising-c4-02-entropy/harmonic.md) 及 [c4-08 的二阶饱和 (1)](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)。在伸缩不变概率的增广网上工作。记号 $\Lambda=\sqrt{\kappa}$，$\mu$ 为内部交换正算子值测度。令 $G(g)=\int g(x)\mu(dx)$，$\nu(p)=I-G(e^{ipx})$，$N_p=\nu(p)Z$。本页上游均为候选，未在单条未平均的切线上使用这些结果。内积对第二槽线性。

## 精确内积

以 $B$ 表[调和稿 (2)](../../20261211-ising-c4-02-entropy/harmonic.md) 的实常数。由横向反射和伸缩，
$$
        \langle Z,\nu(p) Z\rangle=B|p|,\qquad B\ge0 .
$$
此式在 $\Lambda>0$ 的紧段上先计算，再去截断。$\nu(p)$ 受 $\min(2,p^2\Lambda^2/2)$ 控制，故绝对可积。$B=0$ 等价于 [c4-08 的 $q_\kappa=0$](../../20261211-ising-c4-08-even-spectrum/cut.md)。

对 $p\ne0$，定义 $\mathcal K\oplus\mathcal K$ 的向量
$$
                  U_p=(p^{-1} M N_p,N_p).
$$
有
$$
 \boxed{\displaystyle
   \langle U_p,U_q\rangle=B\big(|p|+|q|-|p-q|\big)\qquad(pq\ne0).
 }                                                                  \tag{1}
$$
特别是 $\|U_p-U_q\|^2=2B|p-q|$。两不交参数区间的增量正交。这是 Hilbert 空间等式，本页没有引入额外的高斯场。

**证明。** 将饱和式扣去横向质心一项，如[调和稿 (3)](../../20261211-ising-c4-02-entropy/harmonic.md#内部型)的逐点论证。对实 $g\in C_b^\infty$、$g(0)=0$，该稿 (1) 取 $r=0$ 即给
$$
 \|M G(g) Z\|^2
     =\langle Z,(G(g'^2)-G(g')^2)Z\rangle .
$$
$Z=J_t1$ 为楔模反射下的实型，$M$ 和实剖面测度保持此实型，所以实极化给完整内积。再分别复化两变量，得到
$$
 \langle M G(g)Z,M G(f)Z\rangle
       =\langle Z,(G(\overline{g'} f')-G(g')^*G(f'))Z\rangle .
$$
右边先整体读，近零长度的可积性来自两导数的方差，不能拆成分别发散的项。代 $g(x)=1-e^{ipx}, f(x)=1-e^{iqx}$，加上 $\langle N_p,N_q\rangle$ 后仅余
$$
 \langle Z,(\nu(-p)+\nu(q)-\nu(q-p))Z\rangle ,
$$
得到 (1)。

## 另一侧在质量能量下局部 Lipschitz

以下 $p,q$ 取同一个正紧区间。令
$$
             Y_p=\tfrac{p^2}2\kappa Z_p,\qquad
           \|v\|_{E}=\|(1+M^2)^{1/2}v\|.
$$
则
$$
           \boxed{\displaystyle
             \|Y_p-Y_q\|_{E}\le C|p-q| .
           }                                                       \tag{2}
$$

**证明。** $W=Z_p-Z_q=v_q-v_p$ 在正长度部分有界于二次范数，配合 $\Lambda$ 的正次幂时沿用此表示。由 [接触稿 (3)](../../20261211-ising-c4-02-entropy/contact.md) 对两种长度核求参数导数，在 $s=0$ 附近分别为 $O(s),O(1)$，无穷处有一致指数上界乘多项式，故
$$
     \|\Lambda W\|+\|\kappa W\|\le C|p-q|,\qquad
       \|\Lambda Z_q\|+\|\kappa Z_q\|\le C .
$$
这里只使用原参考长度到物理长度的谱尾支配。令 $g_L(x)=x^2/(1+x^2/L^2)$，$G_L=G(g_L)$。对[调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似)的同一截断作差 $W_\epsilon=Z_{p,\epsilon}-Z_{q,\epsilon}$，有
$$
   (M^2+p^2)W_\epsilon
       =(p-q)J_w[M H_0(\epsilon M)]
                            +(q^2-p^2) Z_{q,\epsilon} .
$$
第一项支在 $\Lambda\le C\epsilon$，范数至多 $C |p-q|\epsilon^{-3/2}$。代入该稿 (4) 型恒等式并令 $\epsilon\downarrow0$，得
$$
 \|(M^2+p^2)^{1/2}G_L W\|^2
    \le 4\|\Lambda W\|^2
               +|p^2-q^2|\,\|G_L Z_q\|\|G_L W\|.                     \tag{3}
$$
这里第一项的点支撑余项以 $G_L^2\le\Lambda^4$ 消去，近似范数至多 $C\epsilon^{-1/2}$ 即够。$\Gamma_{g_L}\le G((g_L')^2)\le4\kappa$，且在固定 $L$ 时也有常数上界。$G_L W_\epsilon,G_L Z_{q,\epsilon}$ 的图极限由调和稿的固定剖面结论保证。共同谱演算给 $\|G_L Z_q\|\le\|\kappa Z_q\|$，$\|G_L W\|\le\|\kappa W\|$。故 (3) 是一致的 $O(|p-q|^2)$。令 $L\to\infty$，$G_L W\to\kappa W$，闭型下半连续性给 $\kappa W$ 的同一图界。用调和稿 (2) 中 $\|\kappa Z_q\|_E\le C$ 处理前系数变化，即得 (2)。

## 剩下的是转动

另取[所有自旋的向量式 (1)–(2)](../global/vector.md)。令 $\mathscr R(p)$ 是该稿的反射换系酉，并写
$$
               V_p=\frac{p^2}{p^2+M^2}v_p .
$$
在 (1) 中令第一变量趋零，第二变量为 $p>0$，得
$$
                  N_p=V_p+\mathscr R(p)Y_p.                          \tag{4}
$$
例如在负行上 $[V_p]_-=Dp^3/((p+iM)(p-iM)^2)$，符合向量式的真实应力余项。$V_p$ 在每个正紧区间按 $\|\cdot\|_E$ 光滑，固定 $p$ 的 $\mathscr R(p)$ 保持质量范数。故由 (1)–(2) 有
$$
   \boxed{\displaystyle
   \lim_{t\to0}
     \frac{\|(1+M^2/p^2)^{1/2}
          (\mathscr R(p+t)-\mathscr R(p))Y_p\|^2}{|t|}
                  =2B.}                                           \tag{5}
$$
确实其余向量增量在平方和空间至多 $O(|t|)$，而 (1) 给总长度 $O(\sqrt{|t|})$。

因此若某个 $p>0$ 上
$$
              \sum_{j\in\mathbb Z}|j|\int_0^\infty M
                                   \|(\Pi_j Y_p)(M)\|^2 dM<\infty ,
                                                                    \tag{6}
$$
则 $B=0$。这里 $\Pi_j$ 是静止系自旋投影。相位 $((p-iM)/(p+iM))^j$ 的增加量平方受 $C\min(1,t^2 j^2 M^2/(p^2+M^2)^2)$ 控制，除以 $|t|$ 并乘回质量权后即可用 (6) 支配，逐项极限为零。(5) 不允许把固定自旋上的导数存在直接用于所有自旋之和。
