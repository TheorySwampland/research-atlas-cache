# 在同一层只数六个标记的簇奇偶

ising-max-10，Lacia。模型为题定三维最近邻单位耦合、精确临界零场无限体积自由态。采用[共同强度 (1)–(7)](palm.md)（4eba84fe）、[共面角 (1)–(3)](flat.md)（26f27246）、[原格条件范数 (1)–(3)](tail.md)（bfcecb9c）、t16v [热秩 (1)–(2)](../../20261211-tangent-uniqueness/thermal/rank.md)、[热荷 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)（Git blob a891ba5f、0e126d28）及各自的候选输入。另见 t16w [任意偶阶热矩 (2)–(5)](../../20261211-conformal-locality/choice/comparison/angular-heat.md)（200e2905）的分离组法则。本页用逐格相对上盖，保留两处方格差的全部量级。

## 图案和判据

把第一层壁面记成 $\mathbb Z^2$，基为 $v_1,v_2$。对有限偶数标记表 $I$，令 $N(I)$ 为 $\mathcal I$ 测得的下述图案质量，

* 每个有限实簇包含偶数个标记；
* 两个无限实簇各包含奇数个标记。

读取完整 FK 分划，允许路径离开该层。标记只在第一层，**不指定任何标记的颜色**。$N(I)<\infty$，因为图案要求一对有序标记分别在两枚无限簇中。令
$$
   P_+=\{0,v_1+v_2\},\qquad P_-=\{v_1,v_2\},\qquad
           z=z_R(\theta)=[R(\cos\theta\,v_1+\sin\theta\,v_2)] .
$$
取任意整数 $n=n(R)$ 满足 $n/R\to\infty$，例如 $n=R^2$，再放两枚标记于 $a=n v_1,\ b=2n v_1$。设
$$
       B_R(\theta)=
       \sum_{\xi,\eta=\pm1}\xi\eta\,
                    N(P_\xi\cup(z+P_\eta)\cup\{a,b\}).
$$
四个正测度项使用同一个 $\mathcal I$。则 $-B_R(0)>0$ 最终成立，且
$$
          \boxed{\quad
       \text{完整 C}\quad\Longleftrightarrow\quad
           \limsup_{R\to\infty}\frac{B_R(\pi/8)}{-B_R(0)}\le0 .
                     \quad}                                        \tag{1}
$$
特别可固定一列从下接近 $\pi/8$ 的有理斜率，逐个斜率 $B_R$ 最终严格负就足够。若失败，一条共同见证列在充分靠近 $\pi/8$ 的这整段上给严格正的归一化极限。未证 (1) 所需的比较。

## 壁上的精确热荷

每个标记用原格正侧自旋 $\sigma_i=S_i+T_i$。展开后只有两色各出现奇数次的项能被 $L_{\rm b}$ 读到。由共同强度稿 (7)，各项恰要求相应的标记类型和所述奇偶；这些类型选择互斥。再将两端用第一层的反射和平移比较，得
$$
                 N(I)=L_{\rm b}\!\left(\prod_I\sigma_i\right)
                        =\tfrac12 L\!\left(\prod_I\sigma_i\right).
                                                                    \tag{2}
$$
确实关于键镜反射后等于整组沿第一轴平移负一格，而 $L_{\rm b}$ 对这种平移减去一份 $L$。故 $B_R(\theta)=L(F_R\sigma_a\sigma_b)/2$，其中 $F_R=d\,\tau_z d$ 是壁面上的两枚方格。

## 把远对移走时不丢小量

记 $V_R=E F_R,\ k_R^2$ 为垂直壁面平移 $R$ 的方格二点。则
$$
 \boxed{\quad
       \frac{2B_R(\theta)}{A(a-b)}
             = V_R(\theta)+O\big(k_R^2 P(R,n)\big),
       \qquad A(a-b)=L(\sigma_a\sigma_b)>0 .
            \quad}                                                  \tag{3}
$$
先将两枚方格分别条件到各自半径小固定倍 $R$ 的盒边界，二次范数各为 $O(k_R)$。两盒不交，由 Markov 分隔得到一个支在 $B_{C R}$ 内的一次绝对矩 $O(k_R^2)$ 的等效读数。其均值仍是 $V_R$，配任意远处自旋后再用热荷也不变，因 $L$ 可逐次取远标定义。减均值后再条件到半径 $n/8$ 的盒边界，热秩稿给条件上确界 $C k_R^2 P(R,n)$。远处 $a,b$ 分别条件到各自半径 $n/8$ 的完整盒边界，各付 $C g_n$。三处替换后用支撑半径 $O(n)$ 的热荷一次范数上盖，得
$$
             |L((F_R-V_R)\sigma_a\sigma_b)|
                     \lesssim k_R^2 P(R,n)\, q_n/p_n.
$$
由热荷比较 $A(a-b)\asymp q_n/p_n$ 得 (3)。误差常数对角度一致。$P(R,n)\to0$，故 (1) 按共面角稿成立。若直接对四项分别作热分离，误差并未保证比方格差小，本页先把两个小端的剪切范数提出。

对照 Comparator C，只有在 (1) 左侧或右侧真正取得后，才按[单格稿](unit.md#解限)的选律链得到所有正格距的同一非零弱极限和全部实 Schwartz 混合矩，可用固定正高斯的实际标准差倒数。任意另一确定正归一在任一格距列有非零弱极限时，无另加矩假设，其极限律为该律乘某正常数。未承诺归一为纯幂。此处已建立的 $\mu_e$ 和 $\mathcal I$ 都不是上述极限场。
