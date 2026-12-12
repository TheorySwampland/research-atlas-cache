# 三次乘积的协方差损失与有号配分

有限二体铁磁 Ising 图，所有参数有限。记 $Z(h)=E_0 e^{h\cdot\sigma}$，$Q_h$ 表原始自旋积矩，$m_h$ 为均值，$C_h$ 为协方差。对四枚允许重合的标记 $d,a,b,c$，置
$$
  B_h=\sum_{\ell=a,b,c} C_h(d,\ell)Q_h(\widehat\ell)
                 -\operatorname{Cov}_h(\sigma_d,\sigma_a\sigma_b\sigma_c),
$$
$\widehat\ell$ 为另外两枚近标。亦即
$$
                B_h=-\kappa_4^h(d,a,b,c)
                          -\sum_{\ell=a,b,c} m_h(\ell)\kappa_3^h(d,\widehat\ell).
$$
零场下它就是负连通四点 $U(d,a,b,c)$。

## 配分平方比较

若 $h\ge |u|$ 逐站成立，便有
$$
                   \boxed{\quad Z(h)^2 B_h \ \ge\ Z(u)^2 |B_u|.\quad}       \tag{1}
$$
尤其 $Z(h)^2B_h$ 在非负场上逐站非减，常数二是所需最小幂。四标同站时 $B_h=2(1-m_h^2)$，取单站图可验必要性。只取非负场和右边零时，由[四阶比较](fourth.md)及 GHS 也可得到。

实际可证如下系数结论。取三份场 $h=f+g$，另一份场 $u=f-g$，在
$$
                     Z(f+g)^3 Z(f-g) B_{f+g}                       \tag{2}
$$
中改用各份未归一配分，则作为 $f,g$ 与全部键的联合 Taylor 级数，所有系数非负。事实上 $B_{f+g}$ 用至多三份同律自旋表示，
$$
 -Q_{dabc}+m_d Q_{abc}
      +\sum_{\ell=a,b,c}\big[Q_{d\ell}Q_{\widehat\ell}
                              -m_dm_\ell Q_{\widehat\ell}\big].
$$
因此 (2) 除去表面分母后为整函数。场 $f,g$ 取非负，之后将 $g$ 换成 $-g$ 作逐项模比较，除去公因子即得 (1)。

## 配色核验

按[固定一站磁化稿 (4)](projection.md)的四副本变换，物理行 $00,10,01$ 依次放置各单项从左到右至多三个因子，第四行 $11$ 给场 $f-g$。总场作用变成
$$
               4 f Y_0+2g(Y_0+Y_1+Y_2+Y_3),
$$
省略站点求和。因此固定 $f$ 半边为零色，而 $g$ 半边允许任一颜色，内部键及单站选择如[四阶稿 (3)](fourth.md)。四条外半边的一位投影子空间 $L\subset\mathbb F_2^4$ 现在**不要求**总偶。仍按 (4) 计算每项的共同归一后权
$$
    W_L(r,s)=\sum_{v\in L,\ v+r\in L^\perp}(-1)^{s\cdot v}.
$$
坐标次序 $d,a,b,c$。以 $e_i$ 为单槽向量，$\mathbf1$ 为全一向量，结果恰是
$$
   -W_L(0,0)+W_L(\mathbf1+e_d,0)
     +\sum_{\ell=a,b,c}\left[W_L(\mathbf1+e_d+e_\ell,0)
                            -W_L(e_\ell,\mathbf1+e_d+e_\ell)\right].
$$
只需四维空间的 67 个子空间。[整数核验](projection.py)列出所有空间逐个求和。按维数零至四，得到正值四的空间数分别是 $0,4,12,4,0$，余者为零。这就证明 (2)。

## 站投影与远端

在另一零场图取任意指定站 $j$，$h$ 为删去 $j$ 后由其正号形成的场，$G$ 为原零场二点。于是
$$
     B_h=U(d,a,b,c)-G_{dj}U(j,a,b,c).
$$
假定各标均不在 $j$，直接按 $\sigma_j=+$ 条件展开即得。由[强制半值 (2)](third.md)，用每枚 $\ell$ 分别作该式的第四标再平均，给出定量下盖
$$
    B_h\ \ge\ \frac13\sum_{\ell=a,b,c}\left[
          m_h(\ell)(-\kappa_3^h(d,\widehat\ell))
          +2\frac{C_h(\ell,d)\prod_{s\in\widehat\ell}C_h(\ell,s)}
                       {C_h(\ell,\ell)}\right].                   \tag{3}
$$

在实际切线，令 $P=\log M$ 为压强，$L$ 为[远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md)。将 $d$ 取为远端，其余标记对非负光滑紧支窗 $a,b,c$ 求和，定义
$$
                B_h^{\rm far}=-D^3L(h)[a,b,c]
                        -\sum_{\ell=a,b,c} DP(h)[\ell]D^2L(h)[\widehat\ell].
$$
则 (1) 对 $B^{\rm far}$ 仍成立，配分换为 $M$，场为光滑紧支实窗，右侧各标记窗可另换为绝对值受该窗支配的任意光滑实窗。证明是原格上先对 (1) 作三槽模比较，再按[强制半值 (4)](third.md)的顺序先耗尽，随后远站除二点送远，最后沿给出切线的网格传递。

## 两站投影缺项

在零场图上取 $S=\{i,j\}$ 及外标 $d,a,b,c$，先钉 $i=+$，再按 $j=\pm$ 分为两背景 $h,u$，其中 $h\ge|u|$。令 $t$ 是前者条件概率，$C_+=C_h$ 等。因对两站的奇函数必为线性，剔除向 $S$ 的投影就得到
$$
 \begin{aligned}
 U_d-G_{dS}G_{SS}^{-1}U_S
       &=t B_h+(1-t)B_u+t(1-t)A,\\
 A&=\sum_{\ell=a,b,c} (C_--C_+)(d,\ell)(Q_+-Q_-)(\widehat\ell).
 \end{aligned}                                                    \tag{4}
$$
这里 $U_z=U(z,a,b,c)$。在减去 $d$ 的条件均值后，原式每项留下条件协方差，近标的原二点则是 $tQ_++(1-t)Q_-$，立即得到公式。由对非负场与绝对值受控场的二点比较有 $A\ge0$。同时 $t/(1-t)\ge Z(h)/Z(u)$，由 (1) 有 $t^2 B_h+(1-t)^2B_u\ge0$。还须处理混合项 $t(1-t)(B_h+B_u+A)$。未证其一般符号，见[删图纠正](deletion.md)。若三个近标有一枚就是 $i$ 或 $j$，对另一枚应用[固定一站磁化稿 (1)](projection.md)，已知所求非负。
