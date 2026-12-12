# 子窗法向非零时的全位置下盖

本端 ising-01，Lacia。候选。接[子窗删差 (1)–(3)、(9)](../walk/filter.md)。近标用 t13s 的[指定配对 (7)–(9)][ray]，远标沿用[单流试验 (4)](../walk/ghost.md)。保留这些原格输入的核验状态。

## 结论

取满足[子窗删差 (1)](../walk/filter.md#结论)的 $U,f,h$，$g_U(1)=1$，$F_U(f)=1$。也可用该稿 (9) 的严格阈值版。则存在只依赖该稿共同数据的 $c>0$，使任意非负光滑紧支体窗 $b$ 满足
$$
         \boxed{\qquad
         D_b F_U(f)\ge c\int g_U(1+|x|_\infty)^2 b(x)\,dx .
         \qquad}                                                   \tag{1}
$$
不需要 $b$ 与 $f$ 或 $h$ 分离，也不需要 $|f|$ 的上盖。放置 $h$ 的固定紧集按原坐标给定；若先平移到原点再应用，右端的距离也以同一原点计算。

## 有限位置的第二端

按[单流试验的两色合并](../walk/ghost.md#合为一枚双流带端分量)的记号，$R$ 是物理长度一对应的格站数，$q_R=G(0,\lfloor R\rfloor e_1)$，$a_R\asymp q_R^{-1/2}$ 是磁单位。记成功删图事件为 $\mathcal E$，要求 $F_D(h)$ 小于指定阈值，$D$ 为删除完整带端分量 $K$ 后的自由图。阈值按滤波稿在格近似时保留严格余量。令 $p_x$ 是鬼试验窗的格胞质量，$w_x=a_R p_x$，$B(K)=\sum_{x\in K} w_x$。$\mu_{xy}$ 为 $xy,\varnothing$ 双电流律乘有限盒二点。对任意固定 $C_*>0$，有
$$
          \sum_x p_x\int\mathbf1_{\mathcal E}\,d\mu_{xy}
                       \ge c_{C_*} q_R ,
                       \qquad |y|_\infty\le C_* R .               \tag{2}
$$
这里的 $p_x$ 有共同有界支撑和共同密度上盖，可先于 $y$ 固定。阈值版 (9) 取[单层稿 (3)–(6)](../walk/boundary.md#强源保留在本盒内)中用过随机移壁与平均避让的鬼试验，以下合并论证相同。

原稿在第一色保留 $2k$ 枚有序鬼标 $x,z_1,\ldots,z_{2k-1}$，$1\le k\le k_0$，使各标间距至少 $\zeta R$，且删除载标分量后已成功，所保留的质量有共同正下盖。可再要求每枚标与 $y$ 的距离至少 $\zeta R$，减小固定的 $\zeta$ 即可。确实所有标都按同一份 $w$ 积分，包含第一枚 $x$；标数固定时 Wick 上盖为固定多份配对和，每条腿为 $w_i w_j G(i,j)$，其总量有界，单端边际至多 $C R^{-3}$。后者用 $p_i\le C R^{-3}$ 和有界宿主内按格距分层求得 $\sum_j p_j G(i,j)\lesssim q_R$。故碰到任一指定的 $\zeta R$ 盒只花费 $O((\zeta+1/R)^3)$，常数不随 $y$ 变。选中的 $k$ 即使依赖 $y$ 也只在固定有限表内。

现在第二色的源为 $y,z_1,\ldots,z_{2k-1}$。按[指定配对 (7)][ray]，把第一色全部载标分量接到 $y$ 的第二色质量至少为 $c q_R^k$，常数依赖放大后的固定盒、标数上盖和分离比例。合并后只会继续删站。沿并图换源，写 $p=2k-1$，得
$$
        \sum_{|x-y|_\infty\ge\zeta R}
            w_x\int\mathbf1_{\mathcal E}B(K)^p\,d\mu_{xy}
                                                \ge c q_R^k .
$$
按[同稿 (9)][ray]，上述范围内固定 $x,y$ 时 $\int B(K)^{2p}\,d\mu_{xy}\le C q_R^{p+1}$。此步只用 $x,y$ 互隔和试验窗共同密度上盖，新增的 $2p$ 个标允许重合。因为 $\sum w_x\lesssim q_R^{-1/2}$，Cauchy 给
$$
         \sum_x w_x\int\mathbf1_{\mathcal E}\,d\mu_{xy}
               \ \ge\ c q_R^{2k-(p+1/2)}=c q_R^{1/2}.
$$
除以 $a_R$ 得 (2)。同一格表上的所有有限位置都可取共同的耗尽门槛。

## 传给首根

取 $C_*$ 足够大。超过该距离时改用[单流试验 (4)](../walk/ghost.md#合为一枚双流带端分量)的 $cG(0,y)$ 下盖。从开始就用同一第一端试验即可，或以一枚固定光滑非负紧支窗 $B$ 同时上盖所有近端试验窗。第二端对 $b$ 作格胞积分，两个端点各给一枚 $a_R$。在 $\mathcal E$ 上使用[子窗删差 (3)](../walk/filter.md#有限图的精确对数下盖)的指数平方及[双流压强 (6)](../walk/budget.md#远端双流给出的上界)，由二点的固定倍程比较，格极限给
$$
     G_U(B,b)+m_B(t f)m_b(t f)\ge
          \frac{c}{(1-t)^2}\int g_U(1+|x|_\infty)^2 b(x)\,dx ,
                              \qquad 0<t<1 .
$$
$m_b=-D_b\log M_U$。对固定 $b$ 先在有限格及充分大自由盒操作，照滤波稿将全图窗与子窗同除以当前全图首根倒数。$b$ 的支撑大小只影响格近似门槛。最后乘 $(1-t)^2$，令 $t\uparrow1$，单根的隐函数公式给左端极限 $D_B F_U(f)\,D_bF_U(f)$。第一因子至多为 $F_U(B)$，有共同上盖。故有 (1)。

## 有效源上的法向

沿用[局部可加稿 (5)](unique.md#两场的共同法向)的固定有效源 $\sigma$ 和绝对连续支撑概率 $\alpha=\psi\,d\sigma$。对 $U=Z,W$ 各有
$$
 \boxed{\qquad
     \psi(x)\ge c\,g_U(1+|x|_\infty)^2
                             \quad \sigma\text{ 几乎处处}.
 \qquad}                                                          \tag{3}
$$
常数可依赖这枚有效源。特别地，$\alpha$ 与 $\sigma$ 等价。体积探针给出的[外部法向密度](unique.md#边界)也有同一下盖，按体积几乎处处理解。

确实固定一枚良子窗 $H=\sigma|_E$，$\alpha(E)>0$。取[局部可加稿 (2)–(3)](unique.md#沿两枚子窗读出一枚磁标)的截断磨光 $f_i,H_i$，在第一枚移动根 $r_1$ 置 $V_i=(1-s_i)f_i+s_i r_1 H_i$，则 $r_1\to1/\alpha(E)$，且 $D_{H_i}F_U(V_i)\ge 1/r_1$。以 $H_i/2\le V_i$ 用 (1)，此时下盖常数与所读的另一端无关。对任意紧支正测度 $k$ 且 $F_U(k)<\infty$，第二端用同核磨光 $k_i$。固定 $\epsilon>0$，有
$$
   1+\epsilon D_{k_i}F_U(V_i)\le F_U(V_i+\epsilon k_i)
             \le F_U(\sigma+\epsilon k)+O(s_i) .
$$
第二步只用 $F_U(|V_i-f_i|)=O(s_i)$，充分晚的截断盒覆盖 $k$，共同磨光不增首根倒数。令 $i\to\infty$、再令 $\epsilon\downarrow0$ 即得
$$
                 \theta_U(k)\ge c\int g_U(1+|x|_\infty)^2\,dk(x)
$$
其中 $\theta_U$ 是沿该方向的右导数。在递增穷尽 $\sigma$ 的各个三点势大集上，取其任意可测子集对 $\sigma$ 的限制为 $k$，按[共同法向 (5)](unique.md#两场的共同法向)左端就是该集的 $\alpha$ 质量，得到 (3)。此结论没有认定体积法向在奇异 $\sigma$ 上存在逐点迹。下盖本身也未给出 $\int\sqrt{\psi}\,d\sigma$ 的上盖。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
