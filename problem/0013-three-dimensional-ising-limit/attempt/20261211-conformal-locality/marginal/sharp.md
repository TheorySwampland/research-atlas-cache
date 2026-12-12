# 去掉放大读数的时间磨光

Lacia。沿用[放大角平均 (1)–(6)](magnify.md)的题定模型、符号及全部候选前提，尤其是各物理零向量的质量型链式法则。再用 02 [有界剖面 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)。本页不要求共同预算闭张成约化原光线荷。固定 $A$ 并令 $z=j(a,b)\eta$ 具有放大稿 (2) 所列输入形式。允许有限个这样的向量相加。

## 无时间平均的二次余项

取 $f$ 为任意 Schwartz 函数，$g$ 也取 Schwartz 函数，不先去零频。用
$$
 \begin{aligned}
    K_{R,q}(y)&=R^2(e^{iqy/R}-1-iqy/R),\\
    Y_N(f,g)&=\int |q|\widehat f(-qt)\widehat g(q)
                        U_{t/L} H_{K_{R,q}} U_{t/L}^*\,dt\,dq .
 \end{aligned}                                                       \tag{1}
$$
$N\ge2,R\ge1,L=NR$。按普通强积分在下列槽上定义。对任一固定 $u_0<\infty$，
$$
 \boxed{\begin{aligned}
    \|(1+D)^{1/2} e^{iua}Y_N(f,g)e^{-iua}z\|&\le C,\\
   \|e^{iua}Y_N(f,g)e^{-iua}z-e^{iva}Y_N(f,g)e^{-iva}z\|
                              &\le C |u-v|^{1/2}
               \qquad (|u|,|v|\le u_0).
 \end{aligned}}                                                      \tag{2}
$$
上盖不依赖 $N,R$，可只用以下两数的乘积乘输入常数，
$$
         \int(1+\omega^2)|\widehat f(\omega)|\,d\omega,\qquad
            \int(1+q^2)|\widehat g(q)|\,dq.
$$
共轭的两窗给伴随配对。此处没有把 $Y_N$ 当作整个 Hilbert 空间上的有界算子。

记 $K=K_{R,q}$，$\theta=t/L$，$V_\theta=U_\theta H_K U_\theta^*$。有 $|K|\le q^2 y^2/2$ 和 $|K'|\le q^2 |y|$。先在 $K$ 乘光滑紧截断 $\chi(y/m)$，$m\to\infty$，两个上盖只差共同常数。对每份实部或虚部，写 $V$ 为对应的实荷。则
$$
        |V|\le Cq^2 Q_\theta,\qquad
        \Gamma_D(V)\le C q^4 (1+\theta^2) Q_\theta .
$$
第二项在未旋转标架用 $\Gamma_a(H_g)=H_{(g')^2}/2$，另两项 $\Gamma_k,\Gamma_b$ 为零，换回旋转后的 $D$ 即得。令 $w=e^{-iua}z$。对任一固定整数 $p$，
$$
            \|Q_\theta^p w\|\le C_{u_0,p}(1+|t|)^{2p}
$$
由放大稿 (3) 在余弦积分内取 $2p$ 次权得出，$w$ 换成 $a w$ 同样成立。先对每个固定旋转用 $w$ 的能量上界，故在该轴的 $b$ 也有上界，可用质量型公式。于是
$$
      \|\sqrt D V w\|^2
        =\Re\langle Dw,V^2w\rangle+\langle w,\Gamma_D(V) w\rangle
              \le C q^4(1+|t|)^4 .
$$
去截断用普通范数的支配收敛和型的下半连续。合并实虚两份，得到
$\|(1+D)^{1/2} V_\theta w\|\le C q^2(1+|t|)^2$。$t$ 积分换成 $\omega=-qt$，所需权至多为 $C(q^2+\omega^2)$。在输出用 $|e^{i(u-v)a}-1|\le C|u-v|^{1/2}\sqrt D$，在输入用 $aw$ 版本积分，即得 (2)。

## 纵零允许留在一侧

取 $f$ 紧支光滑。以下两种条件可任选其一。

* $0\notin\operatorname{supp}f$，$g$ 任意 Schwartz。
* $\widehat g$ 紧支光滑且离零，满足
  $$
              \int q^j\widehat g(q)\,dq=0
                               \qquad(j=-2,-1,0,1).
                                                                    \tag{3}
  $$
  这时 $f$ 可经过纵零。

先假定 $\widehat g$ 离零紧支，$h$ 仍紧支光滑。在两种情形中都有
$$
             Z_N(h,f,g)z
                  =\int h(u)e^{iua} Y_N(f,g)e^{-iua}z\,du .          \tag{4}
$$
首种就是放大稿的消项。次种中 $U_\theta b U_\theta^*$ 和 $U_\theta G U_\theta^*$ 都是 $\theta$ 的至多二次多项式，后者由 $\mathfrak{sl}_2$ 的三维伴随表示或零旋转矩阵直接算出。对 $t^l,\ l=0,1,2$ 的积分，$b$ 项只需 $q^{-l}$ 矩，$G$ 项只需 $q^{1-l}$ 矩，故 (3) 恰好同时充分。每项上先用 Poincaré 光滑槽配对，再按 (2) 及放大稿的能带积分换回普通槽。放大稿 (4) 的局域近似本身只用 $f$ 的支撑，无需避开零点，因此后续均可采用这两种条件。

## 固定法向时间的有侧交换

假定 $\log R=O(N^\gamma)$，某个 $\gamma<1/2$。取两份各自满足上面一种条件的 $f_i,g_i$，且 $\sup\operatorname{supp}f_1<\inf\operatorname{supp}f_2$。取任意两份输入 $v_N,w_N$ 满足本页开头的共同上盖，用
$$
      X_i=e^{iu_i a}Y_N(f_i,g_i)e^{-iu_i a},
                    \qquad u_1\ge u_2 ,
$$
$X_i^\dagger$ 为复共轭窗。则
$$
 \boxed{\quad
    \langle X_1^\dagger v_N,X_2 w_N\rangle
              -\langle X_2^\dagger v_N,X_1 w_N\rangle
                       \longrightarrow0 .
          \quad}                                                     \tag{5}
$$
先取 $\widehat g_i$ 离零紧支。在 $u_i$ 两侧取两份近似单位，第一份的支撑始终严格在第二份右侧，即使 $u_1=u_2$ 也可作单侧选择。固定宽度，用 (4)、[放大稿 (6)](magnify.md#有侧交换)和[根指数以下 (1)](gevrey.md)，得到平均后的极限相等。对第二类条件，作横频 Gevrey 逼近时可精确保留 (3)。在四个互异的正频点附近取固定窄 Gevrey 窗，四矩矩阵由 Vandermonde 可取可逆，扣去逼近误差的四矩即可。极限后送近似单位宽度到零，用 (2)。对于首种条件再由 (2) 去掉 $\widehat g$ 的两端截断。故有 (5)。

线性组合可在超积中直接取 (5) 的两份像的配对，(2) 保证它们的能量紧性。这里尚未证明像仍在同一双预算闭空间。特别是不能未经论证把 $X_i$ 压到该空间以后相乘。若改对时间参数求导，(2) 也不保证原列高能端保留全部半阶图范数。尚未从 (5) 推出这些读数为正。
