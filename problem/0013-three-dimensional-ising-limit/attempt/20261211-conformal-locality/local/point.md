# 点插入及其对任意远资料的导数

本页仍不要求尺度协变。对球 $B_R$ 外的可积函数 $G$，在 $|z|<R/8$，有连续线性泛函
$$
          G\longmapsto \langle T_{\mu\nu}(z)G\rangle,\qquad
    |\partial_z^{\mathbf k}\langle T_{\mu\nu}(z)G\rangle|
                    \le C_{\mathbf k} R^{-3-|\mathbf k|} E|G| .      \tag{1}
$$
这里 $T(z)$ 是点插入。相较于[分离解析核](../stress/kernel.md)，外端允许任意可积函数。例如可取整个球外的一个任意小概率事件。各导数亦是光滑应力窗趋点后的极限，收敛在该外端 $L^1$ 单位球上一致。

## 去掉张量窗

先在 $R=1$ 使用[片区平移公式](translation.md)。取固定支在小球内的光滑窗 $\psi$，用应力的某一固定分量与 $\psi(\cdot-z)$ 配对。在外端检验中，[分离壳代表](../stress/separated.md)可取同一份局部函数的平移 $\tau_z Z_\psi$，并有
$$
               \|Z_\psi\|_\infty\le C\|\psi\|_{C^2}.
$$
故该配对的所有平移导数都有 $C_k\|\psi\|_{C^2}E|G|$ 的一致上盖。这些结论传到 $C^2$ 紧支窗，且在外端的 $L^\infty$ 对偶范数中成立。按[分离核稿](../stress/kernel.md)的恒等式 $\delta_0=(\chi(t)(t_+)^3/6)^{(4)}+q$ 逐坐标卷积，得到点表示及任意阶导数。所得函数在分布意义与原光滑测试配对相同，故不依赖所用的分解。用再高一阶导数的一致界即知小窗趋点在外端对偶范数中一致。由[尺度单位换算](../stress/separated.md)得 (1)。

## 外侧条件代表

记 $\mathcal E_R=\mathcal F_X(\{|x|>R\})$，令 $w_R$ 表 (1) 在 $z=0$ 时相对于 $\mathcal E_R$ 的有界代表。它满足
$$
  E[w_R\mid\mathcal E_{R'}]=w_{R'}\quad(R'>R),\qquad
  w_R\in\bigcap_{\epsilon>0}L^\infty\big(
          \mathcal F_X(\{R<|x|<R+\epsilon\})\big).                   \tag{2}
$$
对平滑应力窗先在 $B_{R/2}$ 内取一份固定有界壳代表。由[球壳条件独立](../radial/space.md)，此代表给出整个 $\mathcal E_R$ 后的条件均值只读所示任一薄壳。该页的球壳条件独立证明不使用尺度律。余下用 (1) 的一致极限和塔式性质即可。这里薄壳分割丢掉的单个球面不影响资料，每个测试可在球面两侧切断再用二阶半范数逼近。对应力的各阶导数相同。对磁场自身，在相同条件下由全正臂和[片区平移](translation.md)得到
$$
             |\partial_z^{\mathbf k}\langle X(z)G\rangle|
                          \le C_{\mathbf k} R^{-|\mathbf k|}g(R)E|G| .
$$
可先用磁窗与更小固定半径的壳，把概率窗的条件均值以 $C g(R)$ 上盖。所有平移导数因而有窗宽一致的界。对磁场的分布极限用平滑逼近及再高一阶导数即得。
