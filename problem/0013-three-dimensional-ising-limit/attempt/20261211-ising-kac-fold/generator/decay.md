# 体迹振幅有任意正幂衰减时的单条轨道

**条件推论。** 用[体迹振幅 (1)](amplitude.md)、t16y [体迹单腿 (1)–(2)](../../20261211-scale-rigidity/traceprobe/bulk.md)、[逐槽修正 (1)–(5)](velocity.md)、t16v [单面重建](../../20261211-tangent-uniqueness/fk/single.md)和 07 [全轨道稿](../../20261211-ising-c4-07-radial-comparison/orbit/average.md)所用的实际磁切线紧性、伸缩轨道及其候选前提。只在固定的一条归一切线 $X$ 上讨论，$g(1)=1$。令 $\gamma>0$ 为 t16y 体迹单腿 (2) 在取原振幅上盖一时的任一有效幂。

假设
$$
   a(s)=s^2\left(2\pi\int_s^\infty r b_X(r)\,dr\right)^{1/2}
             \le C_X s^\delta,\qquad
                     0<s\le1,\quad 0<\delta\le1/2 .                \tag{1}
$$
若 $\int_0^\infty r^4 b_X(r)\,dr<\infty$ 则可取 $\delta=1/2$ 且为小 $o$。确实 $a(s)^2/s=2\pi\int_s^\infty (s/r)^3 r^4 b_X(r)\,dr$，由支配收敛趋零。没有假设[体迹振幅稿 (2)](amplitude.md)的可积性。

## 结论

存在 $\Delta\in[\alpha,\beta]$ 和 $c_X>0$ 使
$$
 \boxed{\begin{aligned}
  g(h)&\sim c_X h^{-\Delta},\\
   X_{[h]}&\longrightarrow X_*
      &&(h\downarrow0),\\
   \|(V-\Delta\xi)(f_h)\|_2
      &\le C_{X,f} h^\nu g(h),
     &\nu&=\frac{\gamma\delta}{\Delta+\gamma-\delta}>0.
 \end{aligned}}                                                     \tag{2}
$$
$X_*$ 是以 $\Delta$ 伸缩协变的实际切线，第二行取整个三维磁场的律。第三行对每枚紧支光滑窗成立，若 (1) 为小 $o$，则该行亦为小 $o$。这里给的是一条实际切线**沿小尺度方向**有单一极限。没有证明它本身总等于极限。

若还假设[右楔包含 (H)](mass.md)，且
$$
       \nu>\Delta-1/2
       \quad\text{或}\quad
       \nu=\Delta-1/2\ \text{且 (1) 为小 }o ,                       \tag{3}
$$
则 $X=X_*$。因此在 $\int r^4 b_X(r)\,dr<\infty$ 和 (H) 下，$\gamma\ge(\Delta-1/2)^2/(1-\Delta)$ 足够。未验证已知压缩幂满足此数值要求。

## 小高度按两份上盖取小

固定非负光滑紧支概率窗 $\phi$。用该窗定义
$$
    \lambda_h=\frac{\langle\xi(\phi_h),V(\phi_h)\rangle}
                         {\|\xi(\phi_h)\|^2},\qquad
     \mathcal P_h Y(f_h)=Y(f_h)
       -\frac{\langle\xi(\phi_h),Y(\phi_h)\rangle}{\|\xi(\phi_h)\|^2}\xi(f_h).
$$
注意本页 $\lambda_h$ 为无量纲校准。记 $Y_s$ 如振幅稿。令 $d$ 是在 $0<s\le h\le1$ 有效的上幂，即 $g(s)/g(h)\le C_X(h/s)^d$，$d>1/2$。开始可用 $d=\beta$。则
$$
 \frac{\|\mathcal P_h Y_s(f_h)\|}{g(h)}
  \le C_{X,f}
     \begin{cases}
        \min((s/h)^\gamma,\,a(s)(h/s)^d),&s\le h,\\
        a(s)\sqrt{h/s},&s>h .
     \end{cases}                                                    \tag{4}
$$
第二份上盖与大高度上盖直接由振幅稿作用于 $f,\phi$，因 $\|\xi(\phi_h)\|\asymp g(h)$。第一份上盖是 t16y 的体迹单腿 (2) 在 $X_{[h]}$ 使用，体迹高度换为 $s/h$，只用原上界一。结合该稿 (1) 的投影积分，(4) 的对数积分上盖 $\|(V-\lambda_h\xi)(f_h)\|/g(h)$。

$s>h$ 贡献为 $O_X(h^\delta(1+|\log h|))$。在 $s\le h$，令 $u=s/h$，以 $u_*=h^{\delta/(d+\gamma-\delta)}$ 切开，按
$$
   \int_0^1\min(u^\gamma,h^\delta u^{\delta-d})\,\frac{du}u
      \le C h^{\nu(d)},\qquad
          \nu(d)=\frac{\gamma\delta}{d+\gamma-\delta}<\delta
$$
得到
$$
                \|(V-\lambda_h\xi)(f_h)\|
                            \le C_{X,f} h^{\nu(d)}g(h).             \tag{5}
$$
若 (1) 为小 $o$，上式积分的 $h^\delta$ 可在小高度项改为 $o(h^\delta)$，改用相应交点得到小 $o(h^{\nu(d)})$。以上常数对 $f=\phi_v$，$1/2\le v\le1$ 一致，因为 t16y 的证明在共同紧支和一致光滑上盖下成立。

按定义，将 (5) 用于 $\phi_v$，得 $|\lambda_{vh}-\lambda_h|\le C_X h^{\nu(d)}$，小 $o$ 情形同样。沿二幂求和并填满相邻区间，$\lambda_h\to\Delta$，误差仍同阶。因此 (5) 可以直接换 $\Delta$。

## 确定磁单位和整律

置 $F(h)=\|\xi(\phi_h)\|_2^2$。逐槽关系给 $\partial_{\log h}\log F=-2\lambda_h$。由 (5) 的正幂，$h^{2\Delta}F(h)$ 有有限严格正极限。因 $F(h)\asymp g(h)^2$，有 $g(h)\asymp_X h^{-\Delta}$，故滑动幂强制 $\alpha\le\Delta\le\beta$。现在 $d=\Delta$ 也有效，重用 (4)–(5) 即得 (2) 末行。

对任意有限组固定面窗 $f_i$，逐槽关系及 Wick 上盖给
$$
     \left|\partial_{\log h} E\prod_{i=1}^n
                         h^\Delta\xi((f_i)_h)\right|\le C h^\nu .
$$
具体地每次将一槽换为 $-h^\Delta(V-\Delta\xi)((f_i)_h)$，其余槽在各固定有限阶范数有界。故各混合矩有极限，且按场单位 $h^\Delta$ 取极限的面律以 $\Delta$ 尺度协变。面律唯一性用磁窗指数矩。沿任一 $X_{[h]}$ 收敛子列再取 $h^\Delta g(h)$ 趋于一枚有限正数。所得实际切线的面律是刚才极限除以该数，而切线二点连续离开对角且在单位距离为一，故此数也唯一。于是 $h^\Delta g(h)\to c_X>0$，全部子列的归一面律一致。单面重建给整个三维极限，伸缩换元给其尺度律。

最后在 (H) 下，若 $V-\Delta\xi$ 不为零，由[矩阵质量谱 (1)](mass.md)在有界质量段取正质量，对每个非零窗都有 $\|(V-\Delta\xi)(f_h)\|_2\gtrsim_{X,f}h^{-1/2}$，见[振幅稿末节](amplitude.md#楔实域下的推论)。与 (2)–(3) 矛盾。注意 $\delta=1/2$ 时，(3) 的等号正好对应 $\gamma=(\Delta-1/2)^2/(1-\Delta)$。若没有另证这个数值下盖，(2) 的第三行仅给某个未标定的严格小幂。
