# 只比较嵌套片并上的一个标量

采用[追加一枚小方片 (1)–(2)](addition.md)、[奇空间张成 (1)](span.md)、[固定片预测上盖 (1)](local.md)、[伸缩势 (2)、(4)](order.md)及其候选前提。全极限选择仍使用 [10 首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)。结论针对[原题 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。以下假设只测试一个指定的片内预测，不需要对所有递增测试作比较。

## 判据

固定任一实际磁切线 $X$。$D,E$ 是有界开面方片的有限并，$P_D$ 是给定完整片迹的条件期望，$a_D$ 是远端磁荷的有界代表。记
$$
       L_X(D,f)=E[V(f)a_D]=\ell_X(P_DV(f)) ,
$$
其中 $V$ 为[单腿速度](velocity.md)，$f$ 光滑紧支，允许与 $D$ 不交。给出一种充分且必要的判据，
$$
 \boxed{\quad
       \exists\,\epsilon_0\in\{1,-1\}\quad
       \epsilon_0\big(L_X(E,f)-L_X(D,f)\big)\ge0
       \quad\text{对所有 } X,\quad
         D\subset E,\quad 0\le f\in C_c^\infty(D) .
       \quad}                                                      \tag{1}
$$
$\epsilon_0$ 要对全部切线相同。(1) 的测试是**一枚** $a_E$，
$$
          L_X(E,f)-L_X(D,f)
                     =E[(V(f)-P_D V(f))a_E].
$$
尚未证明这个符号。下述严格性引理不要求符号，由 (1) 推出 C 时才使用单调性。

## 对所有包含支撑的区域取等

若一条固定切线 $X$ 上，对 (1) 的全部 $D,E,f$ 有
$$
                   L_X(E,f)=L_X(D,f),
$$
则 $X$ 有尺度律。先由正窗扩张到实窗，可从两个区域再扩到共同更大的方片。因此 $L_X(D,f)$ 在 $D$ 包含 $\operatorname{supp}f$ 时仅依赖 $f$。按[单腿上盖 (2)](velocity.md)及 (1) 前的定义，这是一个平移不变分布，故对某实数 $\lambda$，
$$
              E[(V(f)-\lambda\xi(f))a_D]=0
                      \qquad(\operatorname{supp} f\subset D).      \tag{2}
$$
这里只用 $\ell_X(\xi(f))=\int f$。写 $R(f)=V(f)-\lambda\xi(f)$。下面证明
$$
              E[R(f)a_D]=0
                      \qquad(\operatorname{supp} f\cap\overline D
                                         =\varnothing).             \tag{3}
$$
从 (2) 到 (3) 不能直接删去覆盖磁腿的小片，因为 $V$ 在小片上会以磁幂变大。

取固定的非负光滑概率密度 $\phi$ 紧支在 $Q_{1/2}$，$\phi_{h,y}(x)=h^{-2}\phi((x-y)/h)$，$A=A_h(y)=Q_h+y$。让 $y$ 在与 $\overline D$ 分离的固定紧片内变动。此时
$$
              \|R(\phi_{h,y})\|_2\lesssim g(h),\qquad
               \|a_A\|_\infty\lesssim 1/g(h).
$$
按[追加稿 (2)](addition.md)，以 $I=*$ 得
$$
      a_{D\cup A}-a_D=
                C(*;y)\,a_A+O_{L^\infty}(h^\eta/g(h)),
      \qquad C(*;y)=m_D(*,y)-a_Dm_D(y).
$$
$\eta$ 可缩小，$C(*;y)$ 只读 $D$ 且一致有界。对 $R(\phi_{h,y})$ 配对时，误差已为 $o(1)$。置 $B=Q_{\sqrt h}+y$，真面片内预测上盖给
$$
          \|(1-P_B)R(\phi_{h,y})\|_2
                                 \lesssim h^{1/4}g(h).
$$
因此主项中可把 $R$ 换成 $P_B R$，代价 $O(h^{1/4})$。而 $a_A P_B R(\phi_{h,y})$ 只读 $B$，一次范数一致有界，均值按 (2) 对 $A$ 作测试恰为零。与 $C(*;y)$ 配对用[小片相对混合](../../20261211-tangent-uniqueness/fk/mixing.md#不限制事件的正负号或概率)，得 $o(1)$。合起来有
$$
              E[R(\phi_{h,y})(a_{D\cup A}-a_D)]=o(1)
$$
在该紧片一致。按 (2) 对 $D\cup A$ 测试，故 $E[R(\phi_{h,y})a_D]=o(1)$。乘 $f(y)$ 积分，送 $h\downarrow0$ 由光滑测试连续性得到 (3)。

按[奇空间张成 (1)](span.md)，(3) 说明 $R(f)$ 和支在 $\operatorname{supp} f$ 外的每个翻号奇二次读数正交。这里还须从分离的 (3) 过渡到允许重叠的测试。对任一 $D$，把 $f$ 切为严格在 $D$ 内、严格在 $\overline D$ 外和距边界至多 $2h$ 三部分，均可用光滑分割，各自上盖为固定常数。前两部分按 (2) 和 (3) 给零。第三部分用 $O_D(1/h)$ 个半宽 $C h$ 小片和[单腿上盖 (2)](velocity.md)及磁二点行和，二次范数至多
$$
                    C_{D,f} h g(h)=o(1).
$$
故 $R(f)$ 与**每一枚** $a_D$ 正交。用全平面上的 (1) 张成及 $R(f)$ 翻号奇得 $R(f)=0$。最后由[磁腿判据 (4)](velocity.md)得尺度律。这里 $\lambda$ 必为相应正磁维数，也可由单个非零正窗与磁二点的配对得正号。

## 单调性给出的选择

现在假定 (1)，仍取[伸缩势稿](order.md#同时改变探针)支在 $Q_{1/8}$ 且在零附近严格正的 $\phi$，用
$$
          a(X)=\epsilon_0 L_X(Q_1,\phi),\qquad
          a_s(X)=a(\sigma_{\log s}X).
$$
连续性、换元及卷积比较完全沿用该稿 (2)、(4)。确实其中每一步只使用 $L_X$ 在嵌套区域上的数值次序。若 $X$ 无尺度律，上节给至少一组严格的 $D,E,f$。在 $a_s$ 与 $a_r$ 的卷积比较中，$s$ 足够小、$r$ 足够大时，原稿用到的
$$
         Q_s+y\subset D\subset E\subset Q_{3r/4}
                    \qquad(y\in\operatorname{supp} f)
$$
对有限并一样成立。于是 $a_r(X)>a_s(X)$。沿轨道两端具有严格有序的极限，全部端点聚点有尺度律，按同稿末节的 10 首次退出推得完整 C。反向 C 成立时，唯一归一切线有尺度律，$V=\Delta\xi$，(1) 全取等。

## 只加一枚小片

在 (1) 中甚至只须检查 $E=D\cup A$，其中 $A$ 是一枚与 $\overline D$ 有正距的开方片，其直径可要求小于任意预定的 $\delta>0$。有限次添加后即有对互有正距的有限新增片的结论。对一般嵌套 $D\subset E$，将 $E\setminus\overline D$ 以细于 $\delta$ 的二幂网格分为可数枚互不交的开方片，闭包包含在此开集内，允许遗漏零面积网线。先只留有限片，略微内缩使闭包互离，再恢复原有限片并，最后穷尽网格。片迹由内核生成，零面积边线对任一面窗的二次积分无贡献，故这些递增极限确实恢复 $\xi_E$ 的全部资料。以一枚共同外壳的 $W$ 计算 $a_D$，条件期望的二次鞅收敛保证数值比较传到极限。这一步要求同一个直径门槛能用于中途所有旧区域，不由对每个固定 $D$ 各自的小片渐近自动推出。
