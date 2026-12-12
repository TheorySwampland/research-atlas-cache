# 整锥的磁导数只需作为一个型

ising-max-10，Lacia。接[粗糙因果乘子 (1)–(2)](causal.md)、[逐质量场行 (1)–(3)](row.md)（a4fb6ad4）及其上游。固定模型的一枚实际切线，取同一张未来锥标准的网。记 $H$ 为物理能量，$V_s=e^{isD}$ 为整锥模酉，$\phi$ 为磁场。
$$
              L_s(x)=V_s\phi(e^{-s}x)V_s^* .
$$
$D$ 是整锥生成元，与前批有限场行的矩阵无关。以下只谈 $s=0$ 的一次变化，不假定 $V_s$ 对任何非零 $s$ 保持局域行。

## 一个波的条件

在 $dm\,db\,dk/b$ 规范的模质量标架上，设 $\phi$ 的幅度为 $v(m)$，取 $A(\zeta)$ 如逐质量稿 (2)，$A(m)=\sqrt m\,v(m)$。令
$$
      \dot A(\zeta)=\big(\tfrac12+\zeta\partial_\zeta\big)A(\zeta),
                      \qquad a(m)=m^{-1/2}\dot A(m).
$$
先要求
$$
  \boxed{\quad
       (1-i\zeta)^{-N}\dot A(\zeta)\in H^2(\mathbb C_+),\qquad
             \int_0^\infty(1+m)^{-N}\|a(m)\|^2 dm<\infty
                        \quad\text{某个整数 }N .
       \quad}                                                       \tag{1}
$$
外变量换元给 $L_s$ 的真空幅度为 $e^s v(e^s m)$，所以 $a$ 正是其导数。在开质量段，(1) 给 $v$ 的局部一阶弱导数，确实两条 Hardy 边值在实轴紧段按分布求导相符。沿实对数质量积分该导数，$e^t a(e^t m)$ 在带多项式衰减权的二次范数中对 $t$ 连续，因此差商在该图中趋于 $a$。乘任意 Schwartz 时空测试后则在所有物理能量图中成立，真空波对 $D$ 的一阶图也由此可得。具体用
$V_s\phi(f)\Omega=L_s(f_s)\Omega$，$f_s(x)=e^{-3s}f(e^{-s}x)$，导数的另一项只涉及 Schwartz 测试的导数。

再假设 $a(m)$ 逐质量落在某个有限实局域点场行 $F_j$ 的真空列 $v_j(m)$ 的复张成中。所需的 $F_j$ 满足双预解稿的全部条件。此处可以只要求在一份正测度的质量集上成立，仍需 (1)。按逐质量稿的子式证明，因 $\dot A$ 有 (2) 所用的反射及 Hardy 性质，选独立子行可得到
$$
          \dot A(\zeta)=\sum_j\gamma_j(\zeta)A_j(\zeta),\qquad
          \gamma_j=b_j/b_0,\qquad g_j(z)=\gamma_j(i\sqrt z),         \tag{2}
$$
$b_j,b_0$ 有界全纯，$b_0\not\equiv0$。特别落入条件扩展到几乎每个质量，$g$ 在割平面亚纯且实对称，负轴下侧对应正实质量。

## 型上的类空传递

令 $\mathcal D$ 表 $\psi\in\operatorname{Dom}D$ 且 $\psi,D\psi$ 都为物理能量光滑的向量。赋予各阶能量图与同阶 $D$ 图之和的拓扑。实轴的导数
$$
       \dot L(f)=\left.\partial_s L_s(f)\right|_{s=0}
$$
取在 $\mathcal D\times\mathcal D$ 的型上。它由 $i[D,\phi(f)]$ 的型和场测试换元的一项组成，故为温和分布。图上的导数使用 $V_s$ 对 $H$ 的正倍率伸缩，将普通强导数写成 $V_t D\psi$ 的小段积分即可。结论为
$$
       \boxed{\qquad
       \widehat{\dot L}(q)=\sum_j g_j(-q^2)\widehat F_j(q)
                                  \qquad (-q^2\in I)
             \quad}                                                \tag{3}
$$
在任一闭包紧含于 $\{z>0:b_0(i\sqrt z)\ne0\}$ 的开段 $I$ 成立。(3) 只读上述型，不声称 $\dot L$ 本身具有纯能量图的场界。

对粗糙因果乘子稿的改动如下。取 $B'$ 为 $\mathcal M(V_+)'$ 中用小时间和小模参数卷积磨光的有界元，$\xi=B'\Omega$。可从稍早锥的交换代数开始，先模卷积再时间卷积，各留真余量。$B'$ 与 $D$ 的交换子有界，且 $\xi\in\mathcal D$。对未来锥内紧支测试，先用 $L_s(f)B'\Omega=B'L_s(f)\Omega$，后者能直接求普通导数。保定位的 Schwartz 紧截断传到该稿的非紧测试。故对 $\dot L$ 仍有
$$
                    \langle w,\dot L(f)\xi\rangle
                        =\langle w,B'(\widehat f\,a)\rangle
                    \qquad(w\in\mathcal D)
$$
在相同支撑条件下成立，括号中是真空波。粗糙乘子稿中把测试在 $\chi$ 内外拆分，外部只需 Schwartz 收敛，内部用 (1) 的真空波控制即可。组合为 $b_0\dot L-\sum_j b_j F_j$，沿用该稿的平坦因子，故在未来实开集上极限为零。

若 $w\in\mathcal D$ 有紧能量支撑，$Dw$ 同样有紧能量支撑，因 $V_s$ 只作固定倍率变化。对 $\dot L$ 的交换型及测试缩放导数，第一槽能量有界给传递动量支在平移后的闭过去锥，导数也不扩大这个支撑。故仍可用该稿的单侧唯一性。最后说明两槽的稠密性。能量截断 $\chi(H/R)$ 与 $D$ 的交换子是固定常数乘 $(H/R)\chi'(H/R)$，对光滑向量在各图中趋零，故紧能量的 $\mathcal D$ 向量在 $\mathcal D$ 中稠密。第二槽可取时间卷积核 $\eta$ 和模卷积核 $\theta$，使
$$
             v\mapsto \widehat\eta(H)\int \theta(t)V_t v\,dt
$$
从普通空间连续到 $\mathcal D$。由稍早锥交换代数的循环性，固定两卷积作逼近，再令两核趋于单位，对 $\mathcal D$ 向量在各图收敛。卷积前后的元按上述定位选取，即得 (3)。第一槽取紧能量只用于支撑，第二槽可特别取 $\phi(f)\Omega$，其 $\mathcal D$ 性已在 (1) 后验证。
