# 实场删键速度逐坐标非减

保留[输运 (5)](transport.md)的记号。有限连通铁磁图上对非负非零实场 $h$ 记
$$
      Q_{ij}=E_h\sigma_i\sigma_j,\qquad m_j=E_h\sigma_j,\qquad
      B_{ij}(h)=\frac{Q_{ij}-G_{ij}}{m_j},\qquad
      \Gamma_{jk}=Q_{jk}-m_jm_k .
$$
$G$ 为零场。则
$$
                 \boxed{\qquad \partial_{h_k} B_{ij}(h)\ge0 .\qquad}
                                                                    \tag{1}
$$
所有标签都可重复。因此[连续删键 (10)](transport.md)的实流亦保序。在实正锥上证明只用双流换源及 GKS。这一步不需要知道 $B$ 在实正锥上是否联合凹。

## 鬼点的完整分量

以 $o$ 为场鬼，连向每站的键为 $h_i$。双流权用两份加鬼的无源配分作分母。源标签按模二相加，零长路径视作连通。令 $K$ 为两份无源流的完整鬼分量，$D$ 是去掉 $K$ 的原图自由诱导子图。删点处的 $G^D$ 取零。揭出鬼分量后，余图不带鬼边，故有
$$
               \Gamma_{jk}=E^{\varnothing,\varnothing}G^D_{jk}.
                                                                    \tag{2}
$$
确实双流 $jk,\varnothing$ 中 $j$ 不接鬼的质量为 $\Gamma_{jk}$，由换源沿 $j,o$ 路径可知。按 $K$ 分开，在余图第一色付出 $G^D_{jk}$，即得 (2)。

令 $T=E_h\sigma_i\sigma_j\sigma_k$。在双流 $ik,\varnothing$ 中，$j$ 接鬼的质量为 $m_j T$，而 $j$ 接 $k$ 的质量为 $Q_{ij}Q_{jk}$，分别沿 $j,o$ 和 $j,k$ 路径换源。故
$$
 \begin{aligned}
 m_j^2\partial_{h_k}B_{ij}
      &=m_j T-Q_{ij}Q_{jk}+G_{ij}\Gamma_{jk}\\
      &\ge G_{ij}\Gamma_{jk}-
        \operatorname{mass}^{ik,\varnothing}(j\leftrightarrow k,                                                   j\not\leftrightarrow o).
 \end{aligned}
$$
最后一项换源为 $jk,ij$ 且 $j$ 不接鬼的质量。给定完整鬼分量，两色余图皆为零场，第一色有 $jk$，第二色有 $ij$，故该项正好是 $E^{\varnothing,\varnothing}[G^D_{jk} G^D_{ij}]$。揭根时只能保留所有三枚标签均在根外的项，因为原标 $i,k$ 必然相连，交换后的两对也相连。标签重合时由删点取零约定保留同样的限制。于是
$$
       m_j^2\partial_{h_k}B_{ij}\ge
                     E^{\varnothing,\varnothing}
                             [G^D_{jk}(G_{ij}-G^D_{ij})]\ge0         \tag{3}
$$
由 GKS 完成证明。若 $i=j$，原式恒零。若 $i=k$，$ik$ 流为真空，事件仍明确保留 $i$ 在非鬼分量中的要求，(3) 不变。

## 零坐标与单站有限步

$0\le B_{ij}(h)\le m_i(h)$，上盖由 GHS。故零场可取零。若 $i,j$ 不连通，取 $B_{ij}=m_i(h)$，同样非减。在严格正实场中，由 (1) 和常微分方程比较，固定删键路径的 $T$ 逐项非减。对含零坐标的非负窗，可从严格正窗向下逼近，所得极限唯一，仍保留配分恒等式。

若只是在当前图上加一条 $ij$ 键，增量 $b\ge0$，取 $t=\tanh b$，则
$$
      \tanh\alpha=\frac{t B_{ij}(h)}{1+t G_{ij}},
                \qquad Z_{\rm new}(h)=\frac{Z(h+\alpha e_j)}{\cosh\alpha}.
                                                                    \tag{4}
$$
这给有限步的同一实场补偿。它与[虚窗有限步 (6)](transport.md)均只需一枚非负局部场增量，允许该坐标原来取零。
