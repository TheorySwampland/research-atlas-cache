# 直角多边形的有限配分

取[直角修正 (1)](line-corner.md)及[各尺度增量 (1)–(3)](corner-scale.md)的条件，沿任一实际原磁列 $X_R\to X$。固定嵌入的轴向直角多边形 $\Gamma$，将所有坐标乘 $R$ 再一致取整到对偶格，允许各层坐标作 $o(R)$ 的平移，保留相同的相接关系。实际格长为 $n_R$，顶点数 $v$。则
$$
     \boxed{\qquad
          \lim_R\left[F(\Gamma_R)-\tau n_R+vB(R)\right]=\mathcal F_X(\Gamma)
                            \in\mathbb R .
        \qquad}                                                             \tag{1}
$$
因此乘 $e^{\tau n_R-vB(R)}$ 后的原格翻号配分比有有限严格正的同列极限。这里的 $\tau$ 取[直线稿 (2)](line-tension.md)的真实格张力，$B$ 为格点原函数，并未将任一项用首阶渐近替代。

## 一份绝对收敛的积分

记 $\mathcal D$ 为[升温积分 (2)](hot-defect.md)，$L_b$ 为每段 $b$ 所在完整直线，$J_b$ 是垂足在段内的指示。每角 $u$ 的两个出发方向给出两射线并 $V_u$。以 $J_{u,i}$ 记投影到相应整直线上落在正射线的指示，整直线记 $L_{u,i}$。对固定形状选 $\delta>0$ 小到各角半径 $4\delta$ 盒互离且看不到任何其它段。定义
$$
   \begin{aligned}
     M_X(z)={}&\mathcal D_X(\Gamma;z)
                     -\sum_b J_b(z)\mathcal D_X(L_b;z)\\
       &+\sum_u{\bf1}_{|z-u|_\infty\le\delta}
         \left[\sum_{i=1}^2 J_{u,i}(z)\mathcal D_X(L_{u,i};z)
                                      -\mathcal D_X(V_u;z)\right].
   \end{aligned}
$$
所有读数在相应线外，边界集可忽略。则
$$
       \mathcal F_X(\Gamma)=
                \int_{\mathbb R^3} M_X(z)\,d^3z
                       -v\mathcal B_X(\delta).                              \tag{2}
$$
必须按整体 $M_X$ 积分。具体在格上取相同组合，各段、射线的端投影按半权。逐键积分之和恰为 $F-\tau n_R+vB(\delta R)$。每个角小盒内，两枚临近直线扣项逐点抵消。全线与相应 $V_u$ 在固定宽缓冲内相同，距线 $r\le\epsilon R$ 的格点按[局域估计 (3)](line-cost.md)总费用至多
$$
      C_\Gamma\sum_{r\le\epsilon R} R r^2\, r^{-3}(r/R)^{2\alpha}
                        \le C'_\Gamma\epsilon^{2\alpha-1} .
$$
和为二幂求和。角外的细管只需沿最近段作同一比较，远段各项都已无奇性。距中心大于 $KR$ 的总尾由[全格尾 (1)](line-tension.md)及直线分层上盖至多 $C_\Gamma(K^{-2\alpha}+K^{-1})$。故可在剩余紧集用连续的[逐键极限](hot-defect.md)，三方向系数各为三分之一。端指示和角盒边界仅有零测跳集，几何取整的影响消失。用相同估计和 Fatou 得到绝对可积。补回 $v[B(R)-B(\delta R)]$ 即证 (1)–(2)。

## 标度反常

沿同一格将 $a\Gamma$ 改看为尺度 $aR$ 下的 $\Gamma$，由 (1) 精确有
$$
       \mathcal F_X(a\Gamma)=\mathcal F_{X^{[a]}}(\Gamma)
                                       -v\mathcal B_X(a).                    \tag{3}
$$
若这条实际切线有 D，则右边为 $\mathcal F_X(\Gamma)-v b_X\log a$，且 $b_X>0$。每个角贡献相同的标度项。若改为互离的两个多边形并，$n_R$ 及 $v$ 均相加，故
$$
      \mathcal F_X(\Gamma)+\mathcal F_X(\Theta)
                 -\mathcal F_X(\Gamma\cup\Theta)=\mathcal W_X(\Gamma,\Theta).
$$
即使二者套连也成立。这里没有为任意光滑曲线或任意非轴向微观阶梯指定反项。
