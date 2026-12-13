# 重初级态之间的三点平方谱

取[平膜二点的正测度 (1)–(3)](thermal-measure.md)、[微观能窗](microcanonical.md)、[轻场的热范数](light.md)和[末态后裔 (1)](final-state.md)的全部前提。仍取同一实际磁切线 E，真实的球面能量，固定的实空间偶标量 $O$，真空二点单位一。对初态 $H$ 取窗 $I_E$ 内某一固定 $j,\chi,\varepsilon$ 分区的初级本征基，$j\le C E^{2/3}$，$t=(2A/E)^{1/3}$。定义
$$
     \mu_{H,t}^{\rm pr}
          =t^{2d}
             \sum_{\substack{b\ {\rm 非真空初级}\\ \ell\ge0}}
                 W_{bH,\ell}\,
                \delta_{(t(\Delta_b-\Delta_H),\ t\sqrt{\ell(\ell+1)})} ,
$$
用[球谐投影权](thermal-measure.md)。$b$ 计入全部磁量子数。对任意固定 $F\in C_c(\mathbb R\times[0,\infty))$、$\epsilon>0$、$L<\infty$，
$$
    \boxed{\quad
       \frac{\#\{H:|\mu_{H,t}^{\rm pr}(F)-\mu_O(F)|>\epsilon\}}
                   {\#\{H\}}
                                =O_{F,\epsilon,L,C}(t^L).
                     \quad}
 \tag{1}
$$
即固定误差下例外比例快于任意给定的幂。每个分区内可选任意满足上述条件的初级本征基。不说明每一枚微观谱点上的统计，也不声称系数的随机性。角谐波 $\ell$ 是算子插入的角动量，初态有自旋时须保留这个区别。

若 $j=0$，对每份末态多重态 $Q$，自旋 $j_Q$，取任一单位 $n$，写
$$
               |\lambda_{Q O H}|^2
                    =\sum_{m=-j_Q}^{j_Q}
                          |\langle Q,m|O(n)|H\rangle|^2 .
$$
该量与 $n$ 无关，归一即取这条式子。由[点矩阵和径向配对](state.md)，它是两份重初级和一枚轻标量之间的三点系数平方，唯一的自旋结构按上述约定读取。旋转协变给 $\ell=j_Q$，其它投影全零。于是 (1) 直接适用于
$$
     t^{2d}\sum_{Q\ {\rm 非真空初级}}
             |\lambda_{Q O H}|^2
                    \delta_{(t(\Delta_Q-\Delta_H),\,t\sqrt{j_Q(j_Q+1)})}.
 \tag{2}
$$
磁翻号迫使 $Q$ 的磁号为 $O$ 与 $H$ 的磁号之积。空间中心反演号则为 $(-1)^{j_Q}\chi$。尤其[正的非零频谱](thermal-measure.md#空间零动量的贡献)给出与纯对角贡献分开的重态跃迁质量。同一初态向更高、较低两个能量方向都有窗可以检测到。

## 固定时间滤波的有序双点

先令 $\mu_{H,t}$ 包含全部末态，含后裔和真空。固定实数 $u$ 和 $r\ge0$，将夹角 $tr$ 的两枚点同时转动。令
$$
 \begin{aligned}
            Y(n)&=t^d\mathcal S_t O(n),\\
           Q_{u,r}&=\int_{SO(3)}
             Y(g n_0)^* e^{iutD}Y(g n_1)e^{-iutD}\,dg,\qquad
                      n_0\cdot n_1=\cos(t r).
 \end{aligned}
$$
这是[轻场 (4)–(5)](light.md)允许的平均，第二点先在第一点的等距圆上作均匀平均。由[矩阵元恒等式 (3)](thermal-measure.md)，
$$
    \langle H,Q_{u,r} H\rangle =
          \int e^{-2\omega^2}e^{iu\omega}
                    P_\ell(\cos(t r))\,d\mu_{H,t}(\omega,k),
                      \qquad k=t\sqrt{\ell(\ell+1)} .
 \tag{3}
$$
普通热平均则把右边换成 $\mu_t$。式 (3) 的两份高斯因子各来自一侧，故无时间次序歧义。由[投影与集中 (1)–(2)](typical.md)的时间涂抹版本，左边偏离热均值至多 $O(t^{1-\delta})$，除去比例 $O_L(t^L)$ 的基向量，任取固定 $0<\delta<1$。这对任意固定有限组 $(u,r)$ 同时成立。

另有对绝大多数同一窗初态的共同紧性上盖
$$
        \int(1+\omega^2+k^2)e^{-2\omega^2}\,
                                      d\mu_{H,t}(\omega,k)\le C_1 .
 \tag{4}
$$
用[后裔稿 (4)](final-state.md)及 $t\nabla Y$ 的相同证明，按球谐 Parseval，$t^2\ell(\ell+1)$ 的系数由 $t\nabla Y$ 的模平方积分精确给出。能量差用 $t[D,Y]$。失去的比例仍为 $O_L(t^L)$。

## 从滤波恢复紧频带

在 (4) 上，$e^{-2\omega^2}\mu_{H,t}$ 属于质量有界且紧的一族正测度。把 $P_\ell(\cos(t r))$ 换成 $J_0(k r)$ 的误差对这一族一致趋零，只需在两个变量的固定大紧片内作前稿中的 Legendre 极限，在外面取模一上盖。对 $\mu_t$ 同样成立。由[平膜 (1)](thermal-measure.md)前的收敛，(3) 中热平均因此趋于
$$
                  \int e^{-2\omega^2}e^{iu\omega}
                                   J_0(k r)\,d\mu_O(\omega,k).
$$
这一组函数在实 $u,r$ 的可数稠密参数上已经确定有限测度。把 $k$ 坐标均匀铺到二维圆上，恰为三维特征函数。固定 $F,\epsilon$ 后，在 (4) 的弱紧族内，为使 $F e^{2\omega^2}$ 的配对误差小于 $\epsilon$，只需上述有限个特征函数值接近，精度也只取固定正数。否则可在递增有限表上取反例再抽弱极限，违反唯一性。因而不需对随 $t$ 增大的无穷参数表作统一并界。用 (3) 的集中得到 (1) 的全末态版本。

最后由[末态 (1)](final-state.md)，在紧频带上的后裔质量至多 $O_F(t)$，同样有任意高幂小的例外比例。真空能量差趋于负无穷，离开测试支撑。即得 (1)。该比较先在**真实轻场矩阵元**上使用降阶和时间滤波，然后才删去后裔。不能只用初级态在热计数中占的份额来删除。
